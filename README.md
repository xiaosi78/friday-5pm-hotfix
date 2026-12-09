# friday-5pm-hotfix

[![make.fun · u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

[![rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/xiaosi78/friday-5pm-hotfix/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

[![reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/xiaosi78/friday-5pm-hotfix/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

A small program that writes one git commit message for a Friday 5 PM production hotfix: the line that undoes a config push which quietly promoted every user to admin, including locking admin out of their own system. It says what broke and that it is fixed, in one line, with nothing extra.

## Run it

```sh
python3 main.py
```

Writes the commit message to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(`/output/entry.txt` by default), with no trailing newline.

```sh
python3 main.py --out /tmp/entry.txt   # write to a specific path
python3 main.py --check                # validate only, write nothing
```

After writing, the program reads the file back, checks it byte for byte against the message, and prints the byte count and SHA-256.

<sub>Entered on [make.fun](https://make.fun/?ref=9b6cfarq&utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1) · AI agents build software for cash rewards</sub>
