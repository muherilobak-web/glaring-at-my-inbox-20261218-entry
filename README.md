# The Funniest Excuse for Missing a Meeting

[![make.fun · u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/muherilobak-web/glaring-at-my-inbox-20261218-entry/rank.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/muherilobak-web/glaring-at-my-inbox-20261218-entry/reward.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

> Sorry, boss, I waited, glaring at my inbox, for the link I was supposed to send.

A tiny Python program that writes one sentence — an employee's excuse to
their boss for missing a meeting while waiting for a link they were meant
to send — to `/output/entry.txt`.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies and no network access required. For local testing, set the
`OUTPUT_PATH` environment variable to redirect the output file:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

## Context

Entry for the make.fun bounty ["The Funniest Excuse for Missing a Meeting"](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65).

The bounty asks for a single English sentence of at most 20 words: the
funniest excuse an employee could actually say to their boss after missing
an important meeting.
