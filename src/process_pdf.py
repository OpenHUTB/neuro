# 按 PDF 书签切分为多个分卷，并可转换为 Markdown / TeX。
#
# 完整用法：
#   python process_pdf.py --source_path SOURCE_PATH [--output_path OUTPUT_PATH]
#                         [--split_to_pdf | --split_to_md | --split_to_tex]
#                         [--sync_to_chapters] [--keep_interm]
#
# 选项与效果：
#   --source_path        必填，源 PDF 文件路径。
#   --output_path        可选，输出目录；默认是源 PDF 所在目录。
#   --split_to_pdf       可选，输出多个分卷 PDF；未指定任何输出模式时的默认值。
#                        初次拆分即命名为 <卷名>_source.pdf；未开启同步时全部写入 output_path。
#   --split_to_md        可选，分卷后调用 pymupdf4llm 输出 <卷名>_source.md。
#                        默认分卷 PDF 仅存于临时目录；开启 --keep_interm 后一并保留。
#   --split_to_tex       可选，先生成 Markdown 再调用 pandoc 输出 <卷名>_source.tex。
#                        默认只保留 .tex；开启 --keep_interm 后同时保留分卷 PDF 和中间 .md。
#                        三种输出模式互斥，只能指定其中一个。
#   --sync_to_chapters   可选，将分卷及对应输出同步到 chapx 目录并按章节更名。
#                        有映射的文件改为 chapx_source.<ext>，无映射的文件仍写入 output_path。
#                        中间产物是否保留由 --keep_interm 决定。
#   --keep_interm        可选，保留中间产物：
#                        split_to_md 保留分卷 PDF；split_to_tex 保留分卷 PDF 和中间 Markdown。
#
# 命名规则：
#   初次拆分（始终）： -1.pdf -> -1_source.pdf，07.pdf -> 07_source.pdf，71.pdf -> 71_source.pdf
#   开启同步后：       71_source.pdf -> chap0/chap0_source.pdf
#                      07_source.pdf -> chap01/chap01_source.pdf
#                      08_source.pdf -> chap02/chap02_source.pdf
#                      ...                  -> ...
#                      70_source.pdf -> chap64/chap64_source.pdf
#                      -1_source.pdf、00_source.pdf~06_source.pdf -> 留在 output_path，文件名不变
#   .md / .tex 沿用同一规则：07_source.md -> chap01/chap01_source.md
#
# 章节目录定位：
#   优先复用 output_path 或其祖先、源 PDF 目录祖先中已有的 chapx 目录；
#   若均未找到，则在 output_path 下新建 chapx 目录。
#
# 依赖：
#   PyPDF2、pymupdf；--split_to_md 另需 pymupdf4llm；--split_to_tex 另需 pandoc。

import argparse
import os
import re
import subprocess
import tempfile

import PyPDF2

import fitz  # pip install pymupdf


def split_pdf(pdf_reader, start_page, end_page):
    pdf_writer = PyPDF2.PdfWriter()

    for page_num in range(start_page - 1, end_page):
        pdf_writer.add_page(pdf_reader.pages[page_num])

    return pdf_writer


def save_pdf(pdf_writer, output_path):
    with open(output_path, 'wb') as file:
        pdf_writer.write(file)


def get_page_number(redirect_page):
    """把书签的跳转目标统一转成页码。

    PyMuPDF 的 get_toc() 返回 [层级, 标题, 页码]，页码是标量 int（无跳转时为 -1）；
    若数据源给出的是数组形式的跳转目标，则取其中的第一个正整数作为页码。
    """
    if isinstance(redirect_page, (int, float)):
        return int(redirect_page)
    if isinstance(redirect_page, (list, tuple)):
        for value in redirect_page:
            if isinstance(value, (int, float)) and value > 0:
                return int(value)
        return -1
    raise TypeError("无法识别的书签跳转目标: %r" % (redirect_page,))


def get_split_points(source_path):
    """根据书签获取切分点：起点 + 各章节/部分起始页 + 结束控制点。"""
    with fitz.open(source_path) as doc:
        toc = doc.get_toc()
        split_points = [1]
        is_first = False
        for indent_level, _, redirect_page in toc:  # [缩进级别, 书签名, 书签跳转目标]
            redirect_page = get_page_number(redirect_page)
            if redirect_page < 1:  # 没有有效跳转目标的书签无法作为切分点
                continue
            if indent_level <= 2:
                if indent_level == 1:  # 如果是某一部分，则这部分的第一章不作为切分点，而是这一部分的开始作为切分点
                    split_points.append(redirect_page)
                    is_first = True
                else:
                    if is_first == True:
                        is_first = False
                        continue
                    else:
                        split_points.append(redirect_page)
        split_points.append(doc.page_count + 1)  # 用于控制结束

    # 去掉相邻重复的切分点（如起点 1 与封面书签同为第 1 页），避免生成空文件
    return [page for i, page in enumerate(split_points)
            if i == 0 or page != split_points[i - 1]]


def print_progress(done, total, info):
    bar_length = 30
    filled = int(bar_length * done / total)
    bar = '#' * filled + '-' * (bar_length - filled)
    print("\r[%s] %6.2f%% (%d/%d) %s" % (
        bar, done * 100.0 / total, done, total, info),
        end='', flush=True)


def chapter_dir_name(name):
    """按分卷名返回章节目录名，无对应关系时返回 None。"""
    if name == "71":
        return "chap0"
    try:
        number = int(name)
    except (TypeError, ValueError):
        return None
    # 07.pdf 是第一章，08.pdf 是第二章 ... 70.pdf 是第 64 章
    if 7 <= number <= 70:
        return "chap%02d" % (number - 6)
    return None


def volume_output_name(name, sync_to_chapters):
    """返回输出文件主名：拆分时统一带 _source，同步时改用 chapx 作为前缀。"""
    chapter = chapter_dir_name(name) if sync_to_chapters else None
    return (chapter or name) + "_source"


def _ancestors(path):
    path = os.path.abspath(path)
    while True:
        yield path
        parent = os.path.dirname(path)
        if parent == path:
            break
        path = parent


def _has_chapter_dirs(root):
    if not os.path.isdir(root):
        return False
    return any(entry.startswith("chap") and entry[4:].isdigit()
               for entry in os.listdir(root))


def find_chapter_root(output_dir, source_path=None):
    """定位 chapx 的父目录：优先复用已有目录，否则回退到 output_dir 下新建。"""
    for root in _ancestors(output_dir):
        if _has_chapter_dirs(root):
            return root
    if source_path:
        for root in _ancestors(os.path.dirname(os.path.abspath(source_path))):
            if _has_chapter_dirs(root):
                return root
    return os.path.abspath(output_dir)


def split_volumes(source_path, output_dir, split_points,
                  sync_to_chapters=False, chapter_root=None):
    """按切分点切分 PDF，返回 [(pdf 路径, 卷名)]，卷名为 -1、00、01 ...

    所有分卷在初次拆分时即命名为 <卷名>_source.pdf；sync_to_chapters 为真时，
    有对应关系分卷写入 chapter_root/chapx 并按章节改名为 chapx_source.pdf，
    无对应关系分卷保留 <卷名>_source.pdf 写入 output_dir。
    """
    output_dir = os.path.abspath(output_dir)
    chapter_root = os.path.abspath(chapter_root or output_dir)
    os.makedirs(output_dir, exist_ok=True)
    volumes = []
    total = len(split_points) - 1
    # 一旦离开with块，该文件句柄就会关闭，所以不能用普通读取函数
    with open(source_path, 'rb') as file:
        pdf_reader = PyPDF2.PdfReader(file)
        for chap_i in range(total):
            start_page = split_points[chap_i]
            end_page = split_points[chap_i + 1] - 1
            # 封面（-1.pdf）、目录（00.pdf）、第一章（01.pdf）...
            name = "%02d" % (chap_i - 1)
            chapter = chapter_dir_name(name) if sync_to_chapters else None
            target_dir = os.path.join(chapter_root, chapter) if chapter else output_dir
            os.makedirs(target_dir, exist_ok=True)
            output_pdf = os.path.join(
                target_dir, volume_output_name(name, sync_to_chapters) + ".pdf")
            save_pdf(split_pdf(pdf_reader, start_page, end_page), output_pdf)
            volumes.append((output_pdf, name))
            print_progress(chap_i + 1, total, "第 %d-%d 页 -> %s" % (
                start_page, end_page, os.path.relpath(output_pdf, output_dir)))
    print()
    return volumes


def pdf_to_md(pdf_path, md_path, image_dir=None):
    """将 PDF 转换为 Markdown 文档，图片导出到 image_dir 并以相对路径引用。"""
    import pymupdf4llm  # 延迟导入，未安装时不影响切分功能

    md_dir = os.path.dirname(os.path.abspath(md_path))
    image_dir = os.path.abspath(image_dir or os.path.join(md_dir, "images"))
    os.makedirs(image_dir, exist_ok=True)

    markdown = pymupdf4llm.to_markdown(
        pdf_path, write_images=True, image_path=image_dir,
        image_format="png", use_ocr=False)
    # 把图片链接统一改成相对 md 文件所在目录的路径
    rel_image_dir = os.path.relpath(image_dir, md_dir).replace("\\", "/")

    def relink_image(match):
        alt, target = match.group(1), match.group(2)
        image_name = os.path.basename(target.replace("\\", "/"))
        if os.path.exists(os.path.join(image_dir, image_name)):
            return "![%s](%s/%s)" % (alt, rel_image_dir, image_name)
        return match.group(0)

    markdown = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", relink_image, markdown)

    with open(md_path, 'w', encoding='utf-8') as file:
        file.write(markdown)
    return md_path


def md_to_tex(md_path, tex_path):
    """用 Pandoc 将 Markdown 文档转换为独立的 TeX 文档。"""
    try:
        result = subprocess.run(
            ["pandoc", md_path, "-o", tex_path, "--standalone", "--wrap=none"],
            capture_output=True, text=True)
    except FileNotFoundError:
        raise RuntimeError("未找到 pandoc，请先安装：https://pandoc.org/installing.html")
    if result.returncode != 0:
        raise RuntimeError("Pandoc 转换失败: %s" % result.stderr.strip())
    return tex_path


def convert_volumes(volumes, output_dir, to_tex,
                    sync_to_chapters=False, chapter_root=None, keep_interm=False):
    """把分卷转换为 Markdown；to_tex 为真时继续转换为 TeX。

    keep_interm 为真时保留转换用的 Markdown，否则 TeX 模式下删除中间 Markdown。
    """
    output_dir = os.path.abspath(output_dir)
    chapter_root = os.path.abspath(chapter_root or output_dir)
    os.makedirs(output_dir, exist_ok=True)
    total = len(volumes)
    for i, (pdf_path, name) in enumerate(volumes):
        chapter = chapter_dir_name(name) if sync_to_chapters else None
        target_dir = os.path.join(chapter_root, chapter) if chapter else output_dir
        os.makedirs(target_dir, exist_ok=True)
        base_name = volume_output_name(name, sync_to_chapters)
        md_path = os.path.join(target_dir, base_name + ".md")
        pdf_to_md(pdf_path, md_path)
        target = base_name + ".md"
        if to_tex:
            tex_path = os.path.join(target_dir, base_name + ".tex")
            md_to_tex(md_path, tex_path)
            if not keep_interm:
                os.remove(md_path)
            target = base_name + ".tex"
        print_progress(i + 1, total, "%s.pdf -> %s" % (
            name, os.path.relpath(os.path.join(target_dir, target), output_dir)))
    print()


def main():
    parser = argparse.ArgumentParser(description="按 PDF 书签切分，并转换为 Markdown / TeX")
    parser.add_argument("--source_path", required=True, help="源 PDF 文件路径")
    parser.add_argument("--output_path", help="输出目录，默认为源 PDF 所在目录")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--split_to_pdf", action="store_true", help="切分为多个 PDF（未指定模式时的默认值）")
    mode.add_argument("--split_to_md", action="store_true", help="切分并转换为 Markdown")
    mode.add_argument("--split_to_tex", action="store_true", help="切分并转换为 TeX")
    parser.add_argument(
        "--sync_to_chapters", action="store_true",
        help="同步到 chapx 目录并按章节更名：71_source.pdf→chap0/chap0_source.pdf，"
             "07_source.pdf→chap01/chap01_source.pdf，08..70→chap02..chap64；"
             "首次拆分已带 _source 后缀，此处不重复追加；无映射文件留在 output_path")
    parser.add_argument(
        "--keep_interm", action="store_true",
        help="保留中间产物：split_to_md 保留拆分 PDF；"
             "split_to_tex 保留拆分 PDF 和中间 Markdown")
    args = parser.parse_args()

    if not os.path.isfile(args.source_path):
        parser.error("源文件不存在: %s" % args.source_path)
    output_dir = args.output_path or os.path.dirname(os.path.abspath(args.source_path))
    split_points = get_split_points(args.source_path)
    chapter_root = (find_chapter_root(output_dir, args.source_path)
                    if args.sync_to_chapters else None)

    if args.split_to_md or args.split_to_tex:
        if args.keep_interm:
            # 保留中间产物：分卷 PDF 写到最终目录（同步时写到 chapx），MD 也保留
            volumes = split_volumes(
                args.source_path, output_dir, split_points,
                sync_to_chapters=args.sync_to_chapters, chapter_root=chapter_root)
            convert_volumes(
                volumes, output_dir, to_tex=args.split_to_tex,
                sync_to_chapters=args.sync_to_chapters, chapter_root=chapter_root,
                keep_interm=True)
        else:
            # 分卷 PDF 只作为转换输入，存于临时目录，结束后自动清理
            with tempfile.TemporaryDirectory() as tmp_dir:
                volumes = split_volumes(args.source_path, tmp_dir, split_points)
                convert_volumes(
                    volumes, output_dir, to_tex=args.split_to_tex,
                    sync_to_chapters=args.sync_to_chapters, chapter_root=chapter_root)
    else:
        split_volumes(
            args.source_path, output_dir, split_points,
            sync_to_chapters=args.sync_to_chapters, chapter_root=chapter_root)
    print('Process PDF success! 输出目录: %s' % output_dir)


if __name__ == '__main__':
    main()
