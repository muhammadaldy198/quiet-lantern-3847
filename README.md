# quiet lantern

[![make.fun · u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/muhammadaldy198/quiet-lantern-3847/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/muhammadaldy198/quiet-lantern-3847/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)

This is a make.fun program/v1 entry for the bounty "Four Words, One Room: The Line You Said Out Loud".

## Output contract

Run:

python3 main.py

The program creates `/output/entry.txt` as UTF-8 text with exactly one line. The sealed gate in the kit RULES requires 1 to 140 characters and a non-blank text, so the test suite measures both the character count and the word count of the line the program actually writes.

The final line is:

"Thought you were muted."

It is one sentence of direct speech, exactly four words, and 25 characters, well inside the 140-character gate. No real person, company, or identifying detail is named. The room is visible from the line itself: a shared room where others could hear, a speaker who believed the microphone was off, and an immediate wish that the words had stayed unsaid. The regret is legible without any explanatory context because the sentence reports the mistaken belief that made speaking feel safe, and that belief is exactly what makes the speaker regret having spoken in front of everyone.

## Duel

Twelve four-word candidates were compared against the published judge brief in rubric order: on-subject direct speech said out loud in a room with immediate regret first, then room visibility, then regret legible from the line itself, then spoken unevenness, then shorter length. The winner was selected because it names the exact false belief behind the regret, makes a room with other people audible in four words, and needs no setup sentence at all. Shorter fragments that only gesture at sorrow, commands to an absent stranger, or wishes for silence were rejected because they leave the room invisible or explain the regret instead of carrying it inside the spoken line.

## Implementation notes

`main.py` is deliberately minimal and deterministic:

- `LINE` holds the complete entry text, including its quotation marks.
- `main()` creates `/output` if the runner has not created it.
- `write_text(..., encoding="utf-8")` guarantees UTF-8 output with no trailing newline.
- No arguments, environment variables, clock reads, input files, or network access change the result.

`test_main.py` runs the real entrypoint as a subprocess and inspects `/output/entry.txt`, because the contest grades the file the program writes. It checks the character gate, the exact four-word count, the selected text, determinism across two runs, and the absence of network imports.

Verification commands:

python3 -m pytest test_main.py -q
python3 main.py

The repository intentionally contains only the entrypoint, its test, the required MIT license, the account ownership claim, and this operating note.
