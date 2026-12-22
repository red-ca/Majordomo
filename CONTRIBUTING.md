# Contributing a translation

Thank you for helping. You do not need to read code: every text is a line in a JSON file.

## Where things are

- `languages/<code>/ui.json`: the app. The key (left) never changes. You change the text (right).
- `languages/<code>/guide.json`: the Guide. Keys look like `meals_and_cooking` > `p03`. The English version in `languages/en/guide.json` shows what each paragraph says. Topics whose key starts with `checklist_` are the steps of the First steps checklist (`title` is the step, `p01` what to do). In a paragraph, a line starting with `## ` is a sub-title and `**text**` is bold: keep both marks.
- `languages/<code>/game_strings.po`: the names of the actions in the game's menus and the lines butlers and Zois say. Change only the `msgstr` lines. `msgctxt` and `msgid` must stay as they are.
- `languages/en/ui_notes.json`: where each key group shows up in the app.

## Rules

1. **Keep placeholders exactly:** `{0}`, `{n}`. The game fills them in. If the English has one, your text has the same one.
2. **Keep game terms the way the game shows them.** Zoi, Majordomo, WASD and the names in curly quotes (“Butler: Perform On/Off”) are not translated. Use the same word for "butler" everywhere in your language, the way the other texts do.
3. **Neutral wording for the player and Zoi.** The English says "they/their" because the player's Zoi can be anyone. Do the same where your language allows it.
4. **No em dash** (the long dash). Use a comma, a colon, a period or parentheses.
5. **Keep it short in `ui.json`.** The buttons are small. If your text is much longer than the English, check that it still fits.
6. A text identical to English is shown as "possibly untranslated" by the check. That is fine for words that are the same in your language.

## Adding a new language

Copy the `languages/en` folder to `languages/<code>` (use the game's language code, for example `sv` or `pt-BR`), translate the files, add one entry to `languages.json` and open a pull request. Say in the pull request whether you are a native speaker.

## Check before you send

```
python tools/check.py <code>
```

By sending a change you agree that the text may be used in Majordomo under the license of this repository.
