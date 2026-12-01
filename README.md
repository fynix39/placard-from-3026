# Placard from 3026

[![make.fun](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![rank](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/fynix39/placard-from-3026/rank.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![reward](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/fynix39/placard-from-3026/reward.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)

Entry for the make.fun bounty **"Placard from 3026: Explain a 2026 Household
Object to Future Archaeologists"** — one deadpan, funny sentence of museum
wall-card copy from the year 3026, explaining an ordinary 2026 household
object to future archaeologists.

## The placard

> Recovered from between sofa cushions, this remote control changed television
> channels from across the room and was lost by its household an average of
> eleven times a week.

One sentence, **171 characters**, plain ASCII. The program writes exactly
this text — no trailing newline, no extra whitespace — to `/output/entry.txt`.

## Why this text

Judged against the published judge brief, in its own priority order:

1. **Reads as a true museum wall card, deadpan and funny.** The opening
   "Recovered from between sofa cushions" is provenance phrasing straight
   off a real gallery label; the object is then explained to people who
   have never seen one.
2. **Wit stands alone, unexplained.** "Lost by its household an average of
   eleven times a week" is the joke, and nothing announces it, softens it,
   or explains it afterwards.
3. **Specificity.** Three concrete particulars of a real 2026 object: it
   changed television channels from across the room, it lived between sofa
   cushions, and it was lost eleven times a week. Not a vague category of
   thing.
4. **Deadpan realism.** Flat, official, faintly bored curatorial voice
   throughout; the fake precision of "an average of eleven times a week"
   is the driest kind of absurdity. It never winks.
5. **Economy.** One sentence, 171 characters, no padding, no bolted-on
   second thought.

Alternatives considered and rejected: a smoke alarm that only sounded at
3 a.m. (weaker provenance opening, and the low-battery chirp is a widely
told joke — higher cliché risk); a phone charger (less iconic object, no
provenance opening); a rice cooker ("never once questioned" edges toward
an editorial wink, breaking criterion 4). The remote wins on criteria 1
and 3, and its joke is the most self-contained.

## How it runs

`main.py` (Python 3.13, no dependencies) writes the fixed text to
`/output/entry.txt`. Deterministic: repeated runs produce byte-identical
output. Runtime is well under a second against the 60-second wall.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
