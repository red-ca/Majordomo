#!/usr/bin/env python3
"""Builds the files the mod reads from the translation files (maintainer tool).

  python tools/build.py [outdir]     default outdir: dist

Writes lang.js (interface), guide.js (guide) and l10n/<game folder>/Blue_Data.po.
Texts that are missing in a language are left out, the app then shows English.
"""
import json, os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = json.load(open(os.path.join(ROOT, "languages.json"), encoding="utf-8"))


def load(code, name):
    with open(os.path.join(ROOT, "languages", code, name), encoding="utf-8") as f:
        return json.load(f)


def main(out):
    os.makedirs(out, exist_ok=True)
    ui = {L["code"]: load(L["code"], "ui.json") for L in LANGS}
    guides = {L["code"]: load(L["code"], "guide.json") for L in LANGS}
    open(os.path.join(out, "lang.js"), "w", encoding="utf-8", newline="").write(
        "/* Majordomo App texts: one pack per game language (en is the fallback). Generated. */\nwindow.MJ_LANG = "
        + json.dumps(ui, ensure_ascii=False, indent=1) + ";\n")
    topics = []
    for tid, en_t in guides["en"].items():
        t, b = {}, {}
        for L in LANGS:
            c = L["code"]; g = guides[c].get(tid)
            if not g: continue
            t[c] = g["title"]
            b[c] = [g[k] for k in sorted(k for k in g if re.fullmatch(r"p\d+", k))]
        topics.append({"t": t, "b": b})
    open(os.path.join(out, "guide.js"), "w", encoding="utf-8", newline="").write(
        "/* Majordomo App guide: topics with per-language text (en is the fallback). */\nwindow.MJ_GUIDE = "
        + json.dumps(topics, ensure_ascii=False, indent=1) + ";\n")
    for L in LANGS:
        d = os.path.join(out, "l10n", L["mod_l10n_folder"]); os.makedirs(d, exist_ok=True)
        shutil.copy2(os.path.join(ROOT, "languages", L["code"], "game_strings.po"), os.path.join(d, "Blue_Data.po"))
    print("built into", out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "dist"))
