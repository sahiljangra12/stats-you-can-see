# Preservation report

Baseline: `main` before this work (local tag `baseline-2026-12-26`). The older baseline of the original Datawise is commit `e5d64f6`.

| Protected | Check | Result |
|---|---|---|
| 29 films, captions, pictures, data, lesson scripts | checksum, `redesign/protect.py` | 341 of 341 the same |
| Text of 29 episodes, 3 courses and the data page | letter by letter, `redesign/protect.py` | 33 of 33 the same |
| 579 files of the original site | `academy-src/preserve.py` | 554 identical, 25 changed on purpose, 0 problems |
| Addresses | `preserve.py`, link test | none lost |
| Search entries | `preserve.py` | none lost |
| Saved progress | browser tests | kept |
| Logos, fonts, colours, headline, picture on the front page | pictures before and after | the same |

The frame around the pages is taken out before the comparison, because the menu and the footer changed. The list of what is taken out, and the reason for each of the 25 files, stands in `academy-src/preserve.py`.

One change needs a word: `redesign/protect.py` compares the inside of `<main>`. The tab "Deeper", the button "Tools" and the box after the last step are added by a script when the page opens. They are not in the lesson files.
