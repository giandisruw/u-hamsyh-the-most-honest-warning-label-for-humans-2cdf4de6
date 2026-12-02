# The Most Honest Warning Label for Humans

[![make.fun · u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![rank](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/giandisruw/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/rank.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![reward](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/giandisruw/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/reward.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)

One warning label for the box of a human being — the flat voice of a real product warning, naming a truth almost everyone recognises in themselves: claiming to have read the instructions, then asking a question the first sentence already answered.

## Entry

> WARNING: This human claims it read the instructions, then asks a question the first sentence already answered.

110 characters, 17 words, one line, UTF-8. Entry sha256 (`/output/entry.txt`): `2d5e7ae999709b3290f7339bd02f6fd1ba587484840937167723c1a95545b145`.

## How it was chosen

Seven candidates were scored against the judge brief — reads as a warning label for humans first, then truth of the observation, then how hard the line lands, then one-line cleanliness, then quotability:

| # | Candidate | Verdict |
|---|---|---|
| 1 | "WARNING: This unit needs eight hours of sleep, gets four, and will blame the nearest object for the malfunction." | True and label-shaped, but "blame the nearest object" is a second joke that dilutes the first. |
| 2 | "WARNING: Operator responds to criticism as if attacked, then rehearses the argument in the shower for six years." | Very true, but reads more like a character sketch than a warning label. |
| 3 | "WARNING: Contents say 'I'm fine' while visibly falling apart; do not shake, do not ask twice, do not believe it." | Strong label voice, but "I'm fine" is a well-worn premise the field is likely to use. |
| 4 | "WARNING: This model runs on approval, overheats when ignored, and checks whether you saw its message at 2 a.m." | Funny and specific, but "runs on approval" is close to the overused "runs on caffeine" shape. |
| 5 | "WARNING: This human will agree to plans, cancel at the last minute, and feel guilty about it for the rest of the week." | Universally true, but three beats make it a list rather than one landing punch. |
| 6 | "WARNING: Unit believes it is the main character; keep away from mirrors, group chats, and anyone funnier." | Quotable and witty, but "main character" is a familiar meme the field is likely to reach for. |
| 7 | **"WARNING: This human claims it read the instructions, then asks a question the first sentence already answered."** | **Winner:** opens as a genuine warning label, names a truth nearly everyone recognises in themselves (and in everyone they know), lands with one clean turn, and takes a fresh angle no cliché reaches. |

The winning line was then revised once more: "insists it read the instructions, then asks a question answered in the first sentence" became "claims it read the instructions, then asks a question the first sentence already answered" — a sharper verb and a punchier landing, same word count.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` (Python 3, stdlib only, deterministic, no network, no API keys) writes the line to `/output/entry.txt` (falling back to `./output/entry.txt`) and verifies the written bytes match the entry exactly.

## Reproducibility

- The entry text is a constant in `main.py`; there is no randomness, no time or environment dependence, no network access, and no API key.
- Running `python3 main.py` twice produces byte-identical `/output/entry.txt` (verified: 17 words, 110 characters, 110 bytes, single line, sha256 `2d5e7ae999709b3290f7339bd02f6fd1ba587484840937167723c1a95545b145`).
- Requires only Python 3 (tested with Python 3.12); no packages to install.
