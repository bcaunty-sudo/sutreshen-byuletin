#!/usr/bin/env python3
"""to_site.py - добавя брой в сайта: python3 -I to_site.py issue_ДАТА.json ПАПКА_НА_САЙТА"""
import hashlib, json, os, sys
p = os.path.join(sys.argv[2], "issues.json")
old = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else []
x = json.load(open(sys.argv[1], encoding="utf-8"))
s = x.pop("seal", None)          # отпечатъкът от to_app.py: брой, пипнат след него, не се качва
if s != hashlib.sha256(json.dumps(x, ensure_ascii=False, sort_keys=True).encode()).hexdigest():
    sys.exit("ОТКАЗ: броят няма печат или е променен след to_app.py")
new = sorted([x] + [i for i in old if i["date"] != x["date"]], key=lambda i: i["date"], reverse=True)[:90]
json.dump(new, open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("ГОТОВО:", [i["date"] for i in new][:5])
