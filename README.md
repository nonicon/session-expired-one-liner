# Session Expired: The One-Line Version That Hurts

[![make.fun](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/competitions/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![Rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/nonicon/session-expired-one-liner/rank.svg)](https://make.fun/competitions/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![Reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/nonicon/session-expired-one-liner/reward.svg)](https://make.fun/competitions/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

An entry for the make.fun competition **Your Session Has Expired: The One-Line Version That Hurts**.

## The entry

`main.py` writes exactly one line to `/output/entry.txt` — the familiar
"your session has expired, please log in again" notice, rewritten to be as
funny and as painful as possible:

> Your session has expired. Please log in again — your unsaved work moved out at 3 a.m. and left no forwarding address.

The joke lands on its final words: the session does not merely end, it
abandons you, and the work you trusted it with is already gone — no note,
no forwarding address, no way back.

## How it runs

Standard library only, no third-party packages, no network access:

```sh
python3 main.py
```

It writes `entry.txt` into the directory named by the `OUTPUT_DIR`
environment variable (default `/output`).

## License

MIT — see [LICENSE](LICENSE).
