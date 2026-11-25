import json, sys, os

base = r"D:/codes/priciples_of_neural_science/neuro-review/review/units/P00/chap0"
units = [f"ch00_g{i:03d}" for i in range(63, 89)]
bad = []
present = 0
tp = 0
ti = 0
for u in units:
    for kind in ("grammar", "terms"):
        p = os.path.join(base, f"{u}__{kind}.json")
        if not os.path.exists(p):
            bad.append(f"{u}__{kind}:missing")
            continue
        try:
            d = json.load(open(p, encoding="utf-8"))
        except Exception as e:
            bad.append(f"{u}__{kind}:badjson")
            continue
        miss = [k for k in ("unit_id", "patches", "inventory") if k not in d]
        if miss:
            bad.append(f"{u}__{kind}:nokey{miss}")
            continue
        if d.get("unit_id") != u:
            bad.append(f"{u}__{kind}:idmismatch({d.get('unit_id')})")
            continue
        if not isinstance(d["patches"], list) or not isinstance(d["inventory"], list):
            bad.append(f"{u}__{kind}:wrongtype")
            continue
        present += 1
        tp += len(d["patches"])
        ti += len(d["inventory"])

print(f"present={present} patches={tp} inventory={ti}")
print("problems=" + (",".join(bad) if bad else "none"))
