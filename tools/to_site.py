#!/usr/bin/env python3
"""to_site.py - добавя брой в сайта: python3 -I to_site.py issue_ДАТА.json ПАПКА_НА_САЙТА"""
import json, os, sys
p = os.path.join(sys.argv[2], "issues.json")
old = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else []
x = json.load(open(sys.argv[1], encoding="utf-8"))
new = sorted([x] + [i for i in old if i["date"] != x["date"]], key=lambda i: i["date"], reverse=True)[:90]
json.dump(new, open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("ГОТОВО:", [i["date"] for i in new][:5])
