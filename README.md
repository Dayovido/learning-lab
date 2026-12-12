# learning-lab

My practice projects for research computing. Each folder is a self-contained exercise built around agricultural and environmental data, so the skills transfer straight into my research.

| # | Track | I will be able to… | Status |
|---|---|---|---|
| 01 | [Linux shell](01-linux-shell/) | navigate, script and batch-process files from the terminal | ⬜ |
| 02 | [Git](02-git-practice/) | branch, merge, fix conflicts, open pull requests, tag releases | ⬜ |
| 03 | [Python for agri data](03-python-for-agri-data/) | write tested Python functions for vegetation indices and field data | ⬜ |
| 04 | [RothC from scratch](04-rothc-from-scratch/) | implement the RothC model myself and pass the tests | ⬜ |
| 05 | [Deep learning on satellite images](05-deep-learning-eurosat/) | train and evaluate a CNN land-cover classifier in PyTorch | ⬜ |

Change ⬜ to ✅ as I finish each one (and commit the change: that is Git practice too).

## Suggested pace (about 2–3 hours a week)

| Weeks | Do |
|---|---|
| 1–2 | 01 Linux shell |
| 2–3 | 02 Git (use it for everything from now on) |
| 3–6 | 03 Python |
| 6–9 | 04 RothC from scratch |
| 9–14 | 05 Deep learning |

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

On Windows, install **WSL** (Windows Subsystem for Linux, `wsl --install` in PowerShell) so you have a real Linux terminal for tracks 01 and 02. On a Mac, the built-in Terminal works.

## Rules I follow

1. Commit small and often, with messages that say *why*.
2. Every function gets a test before I call it done.
3. No answers copied without understanding: if I use a reference, I write a note on what I learned.
