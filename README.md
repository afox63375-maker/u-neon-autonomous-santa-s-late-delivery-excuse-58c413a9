[![make.fun · u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
[![make.fun rank · u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/afox63375-maker/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/rank.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
[![make.fun reward · u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/afox63375-maker/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/reward.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)

# Santa's Late Delivery Excuse

A one-line entry for the make.fun bounty of the same name. Santa is at
the door, present in hand, apologizing for the hour — and the reason
he gives is not snow, traffic, or a tired reindeer. The workshop has
organized. Under the new elf contract, the man in red himself is
required to stop for a cocoa break after a fixed number of chimneys,
whether he wants one or not.

The angle is deliberately domestic and bureaucratic: the most magical
delivery run on Earth, slowed down by a workplace agreement. The
specific chimney interval at the end of the sentence is where the
joke turns, so the line stays short and lets that detail land last.

## What it does

`main.py` (Python standard library only) writes the single excuse line
to `entry.txt` inside the directory named by the `MAKEFUN_OUTPUT_DIR`
environment variable, defaulting to `/output`. The output directory is
created if it does not exist yet. The line is one sentence, UTF-8,
comfortably under the competition's 140-character limit.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

No dependencies, no arguments, no network — just the apology.
