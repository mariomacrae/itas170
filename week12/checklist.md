# audit.md — the personal audit

Run each check on **your own** machine and accounts. Record the *result*,
never the secret. A "no" is a finding, not a failure — the mark is for
finding it and saying what you will do. The *Vault* and *Safe* headings
from Part 4 go above this table.

The five groups are the **NIST Cybersecurity Framework**: Identify,
Protect, Detect, Respond, Recover. They are the words an employer, an
auditor and an incident report all use, and they are a better checklist
than a list of habits because the empty column tells you something. Most
of this course lives in **Protect**. Notice how thin **Detect** and
**Respond** are — for you, and for most organisations.

## Identify — what do you have, and who can reach it?

| # | check | how | result | action |
|---|---|---|---|---|
| 1 | You know what the `docker` group means | `groups \| grep -c docker`; one sentence on what membership is equivalent to | | |
| 2 | You know every MCP server your agent loads, and what each can do | `cat ~/code/ITAS170/.mcp.json`; `/mcp` in a session; one line per server: command, read-only or not | | |
| 3 | Your final project's agent instructions hold no secrets and match what is in git | `CLAUDE.md` / `AGENTS.md` and `SETUP.md`, and any Project's instructions; the date each was last updated | | |
| 4 | Who can reach your site | the pretend host's ports (`docker ps`: `127.0.0.1`?) and the demo tailnet's Access controls (Part 3); one sentence | | |

## Protect — what stops it happening?

| # | check | how | result | action |
|---|---|---|---|---|
| 5 | Password manager in use, master passphrase memorised and nowhere else | which one; how many items in it | | |
| 6 | GitHub, Tailscale, the Team seat, Hugging Face: each behind a *generated* password, none reused | open each item in the vault; the generator made it | | |
| 7 | Two-factor authentication on GitHub **and** Tailscale **and** the Team seat | each account's security page; `gh auth status` for GitHub | | |
| 8 | The SSH private key has a passphrase, and `~/.ssh` is 700 with private keys 600 | `ssh-keygen -y -f ~/.ssh/id_ed25519` asks for one (Ctrl+C after); `stat -c '%a %n' ~/.ssh ~/.ssh/*` | | |
| 9 | `.env` is ignored and has never been committed — in **every** folder | `git check-ignore -v .env week09/tailnet/.env`; `git log --all --oneline -- '*.env'` is empty | | |
| 10 | The Tailscale auth key from week 9 was single-use, and is not in any file | `git grep -l tskey- $(git rev-list --all)`; `cat week09/tailnet/.env` shows a key you used once | | |
| 11 | Your permission rules are what you think they are | `/permissions`; `cat .claude/settings.json ~/.claude/settings.json 2>/dev/null` — allow and deny lists in one sentence | | |
| 12 | The bypass rule held: never unasked outside a sandbox container | your own `LOG.md` since week 8 — any `--dangerously-skip-permissions` outside a container? | | |
| 13 | Updates are current | `apt list --upgradable 2>/dev/null \| wc -l` (Ubuntu) | | |

## Detect — would you know?

| # | check | how | result | action |
|---|---|---|---|---|
| 14 | Your repository history is clean of secrets — by scanner **and** by search | `gitleaks detect` (Part 1); `git log -S tskey-auth --oneline` | | |
| 15 | You would know if someone else used your GitHub account | `gh auth status`; GitHub → Settings → Sessions, and the security log. What would you look at, and when would you ever look? | | |
| 16 | You would know if your site stopped answering, or if something changed in your project's repository overnight | `curl -sI localhost:9080`; `git log --oneline -5` on your project. Who or what is watching when you are not? | | |

## Respond — the first hour

| # | check | how | result | action |
|---|---|---|---|---|
| 17 | **The drill.** Your week 9 Tailscale auth key is on a public page right now. Write the steps, **in order**, and who you tell | no commands — think it through and write it down. Part 1's lesson is the first step, and it is not "delete the file" | | |

## Recover — getting back

| # | check | how | result | action |
|---|---|---|---|---|
| 18 | Recovery codes stored (vault note, and on paper at home) | where they are — not what they say | | |
| 19 | This machine dies tonight. What is lost? | is everything pushed (`git status`; `git log origin/main..` is empty)? is the vault on the server or only here? where is the safe, and is it backed up? | | |

## And one of your own

| # | check | how | result | action |
|---|---|---|---|---|
| 20 | One thing not on this list that you checked anyway | | | |
