# 按书签把 PDF 切分为多个分卷，并可转换为 Markdown / TeX
# 用法示例：
#   python process_pdf.py --source_path book.pdf
#   python process_pdf.py --source_path book.pdf --output_path out --split_to_md
# 参考：https://blog.51cto.com/u_16213336/8944825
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


def split_volumes(source_path, output_dir, split_points):
    """按切分点切分 PDF 到 output_dir，返回 [(pdf 路径, 卷名)]，卷名为 -1、00、01 ..."""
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
            output_pdf = os.path.join(output_dir, name + ".pdf")
            save_pdf(split_pdf(pdf_reader, start_page, end_page), output_pdf)
            volumes.append((output_pdf, name))
            print_progress(chap_i + 1, total, "第 %d-%d 页 -> %s.pdf" % (
                start_page, end_page, name))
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


def convert_volumes(volumes, output_dir, to_tex):
    """把分卷转换为 Markdown；to_tex 为真时继续转换为 TeX（Markdown 只作中间文件）。"""
    total = len(volumes)
    for i, (pdf_path, name) in enumerate(volumes):
        md_path = os.path.join(output_dir, name + ".md")
        pdf_to_md(pdf_path, md_path)
        target = name + ".md"
        if to_tex:
            md_to_tex(md_path, os.path.join(output_dir, name + ".tex"))
            os.remove(md_path)
            target = name + ".tex"
        print_progress(i + 1, total, "%s.pdf -> %s" % (name, target))
    print()


def main():
    parser = argparse.ArgumentParser(description="按 PDF 书签切分，并转换为 Markdown / TeX")
    parser.add_argument("--source_path", required=True, help="源 PDF 文件路径")
    parser.add_argument("--output_path", help="输出目录，默认为源 PDF 所在目录")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--split_to_pdf", action="store_true", help="切分为多个 PDF（未指定模式时的默认值）")
    mode.add_argument("--split_to_md", action="store_true", help="切分并转换为 Markdown")
    mode.add_argument("--split_to_tex", action="store_true", help="切分并转换为 TeX")
    args = parser.parse_args()

    if not os.path.isfile(args.source_path):
        parser.error("源文件不存在: %s" % args.source_path)
    output_dir = args.output_path or os.path.dirname(os.path.abspath(args.source_path))
    split_points = get_split_points(args.source_path)

    if args.split_to_md or args.split_to_tex:
        # 中间分卷 PDF 放在临时目录，输出目录只保留目标格式
        with tempfile.TemporaryDirectory() as tmp_dir:
            volumes = split_volumes(args.source_path, tmp_dir, split_points)
            convert_volumes(volumes, output_dir, to_tex=args.split_to_tex)
    else:
        split_volumes(args.source_path, output_dir, split_points)
    print('Process PDF success! 输出目录: %s' % output_dir)


if __name__ == '__main__':
    main()
