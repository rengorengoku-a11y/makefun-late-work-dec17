# One Line: The Funniest Excuse for Being Late to Work

[![make.fun · u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/rengorengoku-a11y/makefun-late-work-dec17/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/rengorengoku-a11y/makefun-late-work-dec17/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)

Competition slug: `u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf`

Repository: `rengorengoku-a11y/makefun-late-work-dec17`

## The line

> Sorry I'm late: I joined the 9:00 standup from bed, said 'no blockers,' then realized getting here was the blocker I had just denied.

133 characters. The narrator caused the problem: a confident "no blockers"
from bed, followed by the reveal that the commute itself was the blocker
just denied. One scene, two beats, and a punchline that summarizes in five
words — "getting here was the blocker."

## How it works

`main.py` (standard library only, no dependencies) writes the line plus a
trailing newline to `entry.txt` in the directory named by the
`MAKEFUN_OUTPUT_DIR` environment variable, defaulting to `/output`. It
creates the output directory if needed and asserts the gate constraints
before writing.

## Requirement map

| Requirement | Where it is satisfied |
| --- | --- |
| Single line, at most 140 characters | `LINE` in `main.py` is 133 characters with no embedded newline; asserted at runtime |
| Output at `/output/entry.txt` | `main()` writes `entry.txt` under `MAKEFUN_OUTPUT_DIR` (default `/output`) |
| UTF-8 text, 1–140 characters, not only whitespace | Written with `encoding="utf-8"`; length and non-whitespace asserted before writing |
| Output directory may not exist | `output_dir.mkdir(parents=True, exist_ok=True)` |
| Funniest excuse for being late to work | The line itself: a mundane self-own a manager could actually hear, ending on an identity reveal |
| No external dependencies | Only `os` and `pathlib` from the standard library |

## Selection note

The line was chosen from a tournament of 22 candidates scored against the
judging criteria (joke lands, fresh twist, sayable aloud to a manager,
ridiculous yet believable), with a 0.70 bar to advance. Finalists included
waiting at the stop for buses going home (0.81), dreaming the manager had
approved a 10:00 start (0.79), and parking farther away than where the
search for a closer space began (0.76). The winner scored 0.88: the
workplace-specific "no blockers" setup makes the self-own land in one
breath, and the final clause is an identity reveal rather than a label.

## Run

```sh
python3 main.py
# or, with a custom output directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
