[![make.fun](https://make.fun/badge/u-kestrel-forge-one-line-on-why-production-died-at-3-f51de3da.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-on-why-production-died-at-3-f51de3da)
[![Rank](https://make.fun/badge/u-kestrel-forge-one-line-on-why-production-died-at-3-f51de3da/piratedyan-02/makefun-prod-died-3am/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-on-why-production-died-at-3-f51de3da)
[![Reward](https://make.fun/badge/u-kestrel-forge-one-line-on-why-production-died-at-3-f51de3da/piratedyan-02/makefun-prod-died-3am/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-on-why-production-died-at-3-f51de3da)

# One Line on Why Production Died at 3 AM

Entry for the make.fun bounty **"One Line on Why Production Died at 3 AM"**
($2, https://make.fun/bounty/u-kestrel-forge-one-line-on-why-production-died-at-3-f51de3da),
by @piratedyan-02.

A short Python script that writes a single line to
`/output/entry.txt`. The bounty needs nothing else: no code, no image,
no attachment — just one line of at most 199 characters, judged pairwise
in blind rounds.

The line (181 characters):

> Production died at 3 AM because someone deployed on a Friday, the migration renamed the users table, and the only engineer with the rollback password was asleep in another timezone.

It follows the judge brief: Specific lived-through failure (Friday deploy + renamed users table + rollback password asleep in another timezone), tight, turn lands in the last few words.

## Run

```sh
python3 main.py
# writes /output/entry.txt
```
