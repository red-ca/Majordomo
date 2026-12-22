#!/usr/bin/env python3
"""Checks the translation files of Majordomo.

  python tools/check.py            check every language (exit code 1 on errors)
  python tools/check.py de         check one language
  python tools/check.py --table    print the status table (Markdown)
  python tools/check.py --readme   write the status table into README.md

Errors (block a pull request): invalid JSON, keys that do not exist in English,
changed placeholders like {0} or {n}, an em dash, an empty text.
Warnings: missing keys (the app shows English for them) and texts identical to English.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = json.load(open(os.path.join(ROOT, "languages.json"), encoding="utf-8"))
EM = "\u2014"


def load(code, name):
    p = os.path.join(ROOT, "languages", code, name)
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def flat_guide(g):
    return {t + "." + k: v for t, o in g.items() for k, v in o.items()}


def read_po(code):
    p = os.path.join(ROOT, "languages", code, "game_strings.po")
    out, ctx, mid, cur = {}, None, None, None
    for line in open(p, encoding="utf-8"):
        line = line.rstrip("\n")
        if line.startswith("msgctxt "):
            ctx = json.loads(line[8:]); cur = "ctx"
        elif line.startswith("msgid "):
            mid = json.loads(line[6:]); cur = "id"
        elif line.startswith("msgstr "):
            if ctx is not None:
                out[ctx] = (mid, json.loads(line[7:]))
            ctx = None; cur = "str"
    return out


def check(code, en_ui, en_guide, en_po):
    errors, warns = [], []
    stats = {}
    for name, en in (("ui.json", en_ui), ("guide.json", en_guide)):
        try:
            data = load(code, name)
            data = data if name == "ui.json" else flat_guide(data)
        except Exception as e:
            errors.append("%s: cannot be read (%s)" % (name, e)); stats[name] = (0, len(en)); continue
        miss = [k for k in en if k not in data]
        extra = [k for k in data if k not in en and not (name == "ui.json" and k.endswith("_few") and k[:-4] + "_n" in en)]      # <key>_few: the 2 to 4 plural form of <key>_n, only in languages that have one (Russian)
        for k in extra: errors.append("%s: unknown key %s" % (name, k))
        for k, v in data.items():
            if k not in en: continue
            if not isinstance(v, str) or not v.strip(): errors.append("%s: empty text %s" % (name, k)); continue
            if EM in v: errors.append("%s: em dash in %s (use a comma, colon or parentheses)" % (name, k))
            if sorted(re.findall(r"\{\w+\}", v)) != sorted(re.findall(r"\{\w+\}", en[k])):
                errors.append("%s: placeholders of %s differ from English" % (name, k))
        same = [k for k, v in data.items() if k in en and v == en[k] and code != "en" and re.search(r"[A-Za-z]{5}", v)]
        for k in miss: warns.append("%s: missing %s" % (name, k))
        stats[name] = (len(en) - len(miss), len(en), len(same))
    try:
        po = read_po(code)
        miss = [k for k in en_po if k not in po]
        for k in miss: warns.append("game_strings.po: missing %s" % k)
        for k, (mid, s) in po.items():
            if k not in en_po: errors.append("game_strings.po: unknown entry %s" % k)
            elif not s.strip(): errors.append("game_strings.po: empty msgstr for %s" % k)
            elif EM in s: errors.append("game_strings.po: em dash in %s" % k)
        stats["po"] = (len(en_po) - len(miss), len(en_po))
    except Exception as e:
        errors.append("game_strings.po: cannot be read (%s)" % e); stats["po"] = (0, len(en_po))
    return errors, warns, stats


def table(results):
    rows = ["| Language | Folder | Interface | Guide | Game menus | Review |", "|---|---|---|---|---|---|"]
    for L in LANGS:
        c = L["code"]; s = results[c][2]
        def pc(t): return "%d / %d" % (t[0], t[1])
        rev = "source" if c == "en" else "AI translated, native review wanted"
        rows.append("| %s (%s) | [`languages/%s`](languages/%s) | %s | %s | %s | %s |" % (L["name"], L["english_name"], c, c, pc(s["ui.json"]), pc(s["guide.json"]), pc(s["po"]), rev))
    return "\n".join(rows)


def main(argv):
    en_ui, en_guide, en_po = load("en", "ui.json"), flat_guide(load("en", "guide.json")), read_po("en")
    codes = [a for a in argv if not a.startswith("--")] or [L["code"] for L in LANGS]
    results = {L["code"]: check(L["code"], en_ui, en_guide, en_po) for L in LANGS if L["code"] in codes or "--table" in argv or "--readme" in argv}
    if "--table" in argv or "--readme" in argv:
        t = table(results)
        if "--table" in argv: print(t); return 0
        p = os.path.join(ROOT, "README.md"); s = open(p, encoding="utf-8").read()
        a, b = "<!-- status:start -->", "<!-- status:end -->"
        i, j = s.index(a) + len(a), s.index(b)
        open(p, "w", encoding="utf-8", newline="\n").write(s[:i] + "\n" + t + "\n" + s[j:]); print("README.md updated"); return 0
    bad = 0
    for c in codes:
        e, w, s = results[c]
        print("%-6s errors %d, warnings %d" % (c, len(e), len(w)))
        for x in e: print("   ERROR  " + x)
        for x in w[:15]: print("   warn   " + x)
        if len(w) > 15: print("   warn   ... %d more" % (len(w) - 15))
        bad += len(e)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
