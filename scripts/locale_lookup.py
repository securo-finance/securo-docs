import json
import sys

BASE = "/home/agentes/agentes/securo/alcione-38f338d3/repos/securo-finance/securo/frontend/src/locales/"
en = json.load(open(BASE + "en.json", encoding="utf-8"))
pt = json.load(open(BASE + "pt-BR.json", encoding="utf-8"))


def walk(d, prefix=""):
    for k, v in d.items():
        p = prefix + "." + k if prefix else k
        if isinstance(v, dict):
            yield from walk(v, p)
        else:
            yield p, v


def get(d, path):
    for part in path.split("."):
        d = d.get(part, {}) if isinstance(d, dict) else {}
    return d


wanted = sys.argv[1:]
for path, value in walk(en):
    if isinstance(value, str) and any(w == value for w in wanted):
        print(path, "|", value, "|", get(pt, path))
