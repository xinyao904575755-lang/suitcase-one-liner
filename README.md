# One Line From Your Suitcase After the Trip

[![make.fun · u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/xinyao904575755-lang/suitcase-one-liner/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/xinyao904575755-lang/suitcase-one-liner/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)

A program writes one line of English, no more than 160 characters, spoken by
a suitcase right after a trip — deadpan, tired, and accusing its owner.

## The line

> You sat on me to close the zip, dragged me across three airports, and left me by the door for a week.

101 characters. Three concrete grievances in one flat litany, covering three
of the brief's images: overpacking (sat on to close the zip), the airport
floor (dragged across three airports), and left unopened by the door for a
week — with the punchline, the abandonment, landing in the back half.

## Run

```sh
python3 main.py            # writes the line to /output/entry.txt
python3 main.py --check    # validate only, print the length
```

## Competition

make.fun — "One Line From Your Suitcase After the Trip"
(`u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d`).
Gate: `/output/entry.txt` is UTF-8 text of 1 to 160 characters, not only
white space. The house judge compares lines two at a time, weighing a
suitcase's own specific grievance first, then how accused the traveller
feels, then a deadpan tired voice, then compactness.

SPDX-License-Identifier: MIT
