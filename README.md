# Majordomo: translations

**Majordomo** is a mod for **inZOI** that lets you hire butlers who cook, serve, clean, do the laundry, garden, repair things and look after your household. This repository holds the **texts of the mod in every language**, so anyone can read them, fix them or suggest a better translation.

**Download the mod:** [CurseForge](https://www.curseforge.com/inzoi/script-mod/majordomo) | [Nexus Mods](https://www.nexusmods.com/inzoi/mods/1914)

## Languages

Each language has its own folder with the same files. Pick yours:

| Language | In English | Folder |
|---|---|---|
| English | English | [`languages/en`](languages/en) |
| 한국어 | Korean | [`languages/ko`](languages/ko) |
| 简体中文 | Chinese (Simplified) | [`languages/zh-CN`](languages/zh-CN) |
| 繁體中文 | Chinese (Traditional) | [`languages/zh-TW`](languages/zh-TW) |
| 日本語 | Japanese | [`languages/ja`](languages/ja) |
| Русский | Russian | [`languages/ru`](languages/ru) |
| Español | Spanish | [`languages/es`](languages/es) |
| Português (Brasil) | Portuguese (Brazil) | [`languages/pt-BR`](languages/pt-BR) |
| Português (Portugal) | Portuguese (Portugal) | [`languages/pt-PT`](languages/pt-PT) |
| Deutsch | German | [`languages/de`](languages/de) |
| Français | French | [`languages/fr`](languages/fr) |
| Italiano | Italian | [`languages/it`](languages/it) |
| Polski | Polish | [`languages/pl`](languages/pl) |
| Türkçe | Turkish | [`languages/tr`](languages/tr) |
| Nederlands | Dutch | [`languages/nl`](languages/nl) |

`en` is the source: every other language is a translation of it. The texts here match **Majordomo 2.5.0**.

## What is in a language folder

| File | What it is |
|---|---|
| `ui.json` | The app: buttons, labels, messages. One line per text, `"key": "text"`. |
| `guide.json` | The in-game Guide. Each topic has a `title` and numbered paragraphs (`p01`, `p02`, ...). |
| `game_strings.po` | The texts the game itself shows: the names of the actions the mod adds to the game's menus (for example "Butler Table: Assign / Unassign") and the lines butlers and Zois say in speech bubbles. |

The `en` folder also has `ui_notes.json`: it says where each group of keys shows up in the app and adds notes for tricky texts.

Not in this repository: the What's New page and the short messages the mod shows on screen (for example when a butler quits).

## Status

<!-- status:start -->
| Language | Folder | Interface | Guide | Game texts | Review |
|---|---|---|---|---|---|
| English (English) | [`languages/en`](languages/en) | 754 / 754 | 189 / 189 | 1495 / 1495 | source |
| 한국어 (Korean) | [`languages/ko`](languages/ko) | 754 / 754 | 189 / 189 | 1495 / 1495 | AI translated, native review wanted |
| 简体中文 (Chinese (Simplified)) | [`languages/zh-CN`](languages/zh-CN) | 754 / 754 | 189 / 189 | 1495 / 1495 | AI translated, native review wanted |
| 繁體中文 (Chinese (Traditional)) | [`languages/zh-TW`](languages/zh-TW) | 754 / 754 | 189 / 189 | 1495 / 1495 | AI translated, native review wanted |
| 日本語 (Japanese) | [`languages/ja`](languages/ja) | 754 / 754 | 189 / 189 | 1495 / 1495 | AI translated, native review wanted |
| Русский (Russian) | [`languages/ru`](languages/ru) | 754 / 754 | 189 / 189 | 1495 / 1495 | AI translated, native review wanted |
| Español (Spanish) | [`languages/es`](languages/es) | 754 / 754 | 189 / 189 | 1495 / 1495 | AI translated, native review wanted |
| Português (Brasil) (Portuguese (Brazil)) | [`languages/pt-BR`](languages/pt-BR) | 754 / 754 | 189 / 189 | 1495 / 1495 | AI translated, native review wanted |
| Português (Portugal) (Portuguese (Portugal)) | [`languages/pt-PT`](languages/pt-PT) | 754 / 754 | 189 / 189 | 1495 / 1495 | AI translated, native review wanted |
| Deutsch (German) | [`languages/de`](languages/de) | 754 / 754 | 189 / 189 | 1495 / 1495 | AI translated, native review wanted |
| Français (French) | [`languages/fr`](languages/fr) | 754 / 754 | 189 / 189 | 1495 / 1495 | AI translated, native review wanted |
| Italiano (Italian) | [`languages/it`](languages/it) | 754 / 754 | 189 / 189 | 1495 / 1495 | AI translated, native review wanted |
| Polski (Polish) | [`languages/pl`](languages/pl) | 754 / 754 | 189 / 189 | 1495 / 1495 | AI translated, native review wanted |
| Türkçe (Turkish) | [`languages/tr`](languages/tr) | 754 / 754 | 189 / 189 | 1495 / 1495 | AI translated, native review wanted |
| Nederlands (Dutch) | [`languages/nl`](languages/nl) | 754 / 754 | 189 / 189 | 1495 / 1495 | AI translated, native review wanted |
<!-- status:end -->

The translations are **AI assisted** and have not been reviewed by native speakers yet. Corrections are very welcome. "x / y" is how many texts exist in the language out of the English total; the app shows English for any text that is missing.

## How to help

1. Open your language folder and the same file in `languages/en`. Compare them line by line.
2. Fix a text, or fill one that is missing, and send it:
   - **Pull request:** edit the file on GitHub (the pencil button) and propose the change. A check runs on your change and tells you if something is wrong.
   - **No GitHub skills?** Open an [issue](../../issues/new?template=translation.yml) with the key, the current text and your suggestion.
3. Read [CONTRIBUTING](CONTRIBUTING.md) first. It lists the few rules (placeholders, game terms, no em dash).

## Check your changes

```
python tools/check.py de      # one language
python tools/check.py         # every language
```

It reports missing texts, unknown keys, changed placeholders like `{0}`, and em dashes.

## What is in this repository

Only the translation files and the small tools to check them. The mod itself is not published here. A maintainer builds the mod's text files from these folders with `tools/build.py`.

## Credits and links

Made by **redm**. CurseForge: https://www.curseforge.com/inzoi/script-mod/majordomo. Nexus Mods: https://www.nexusmods.com/inzoi/mods/1914. Discord: http://discord.gg/NK3WPn6R7H. Ko-fi: https://ko-fi.com/redmods.

Released under the license in [LICENSE](LICENSE).
