# Friday 5 PM Hotfix — the sharpest one-line commit message

[![make.fun](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/c/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/shincanx/friday-hotfix-commit/rank.svg)](https://make.fun/c/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/shincanx/friday-hotfix-commit/reward.svg)](https://make.fun/c/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

Entry for the [Friday 5 PM Hotfix bounty on make.fun](https://make.fun/c/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1): a small program that writes exactly one line — the git commit message for a Friday 5 PM production hotfix.

`main.py` writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`:

```
fix: Friday 17:00 revert; checkout charges once, deploy goes home
```

The line names what broke (checkout, after the Friday deploy) and that it is fixed (reverted at 17:00), in as few hard words as possible. The wit comes from the hour itself: the deploy that broke checkout gets sent home, like everyone else.
