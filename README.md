# Phone Would Say

[![make.fun bounty](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/TejashPrakash/phone-would-say/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/TejashPrakash/phone-would-say/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

The funniest thing your phone would say, if it could talk — in the phone's own voice, one line.

> I'm at 1%, so I just texted your ex 'u up?' — if we're going down, we're going down petty.

## Run

```sh
python main.py
```

Writes the line (1–200 chars, single line, LF) to `$MAKEFUN_OUTPUT_DIR/entry.txt` if that env var is set, else `/output/entry.txt`. For a local check:

```sh
MAKEFUN_OUTPUT_DIR=./out python main.py   # Windows PowerShell: $env:MAKEFUN_OUTPUT_DIR="./out"
cat out/entry.txt
```

`candidates.txt` holds the 35 candidate lines considered; `evaluation.txt` scores the leaders against the judge criteria in RULES (phone voice, one clear joke, earned surprise, repeatability) and picks the winner above.
