Status: {"serverUrl":null,"lastSync":"2026-12-14T05:40:13.656Z","userEmail":"mario.macrae@itas.ca","userId":"7af81ab3-8a61-4aba-beee-b4cd010e6132","status":"locked"}
Version: 2026.11.2
bw list items --search github | grep -c '"name"' output: 1
printenv DEPLOY_TOKEN | wc -c output: 1

# Safe:
I would put my BitWarden Vault and my SSH private key in the vault. I would make it a specific passphrase to memorize, keep it in another authenticator besides bitwarden, and store a paper copy at home in a secure location.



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
| 1 | You know what the `docker` group means | `groups \| grep -c docker`; one sentence on what membership is equivalent to |Yes|Being in docker group means that you can run docker commands without sudo. |
| 2 | You know every MCP server your agent loads, and what each can do | `cat ~/code/ITAS170/.mcp.json`; `/mcp` in a session; one line per server: command, read-only or not |Yes| |
| 3 | Your final project's agent instructions hold no secrets and match what is in git | `CLAUDE.md` / `AGENTS.md` and `SETUP.md`, and any Project's instructions; the date each was last updated |Yes |2026-12-13 |
| 4 | Who can reach your site | the pretend host's ports (`docker ps`: `127.0.0.1`?) and the demo tailnet's Access controls (Part 3); one sentence |127.0.0.1 shows as port | |

## Protect — what stops it happening?

| # | check | how | result | action |
|---|---|---|---|---|
| 5 | Password manager in use, master passphrase memorised and nowhere else | which one; how many items in it |Yes, memorized |Bitwarden, 4 items |
| 6 | GitHub, Tailscale, the Team seat, Hugging Face: each behind a *generated* password, none reused | open each item in the vault; the generator made it |Yes for GitHub, not for Team seat. Did not reuse anything. |GitHub is only in the vault, password is generated. |
| 7 | Two-factor authentication on GitHub **and** Tailscale **and** the Team seat | each account's security page; `gh auth status` for GitHub |Only for github|2FA on for github, all sessions recognized. Recovery code saved. Could update Claude password.
|
| 8 | The SSH private key has a passphrase, and `~/.ssh` is 700 with private keys 600 | `ssh-keygen -y -f ~/.ssh/id_ed25519` asks for one (Ctrl+C after); `stat -c '%a %n' ~/.ssh ~/.ssh/*` |Yes, ssh is 700/private is 600 |Ssh keygen asks for passphrase |
| 9 | `.env` is ignored and has never been committed — in **every** folder | `git check-ignore -v .env week09/tailnet/.env`; `git log --all --oneline -- '*.env'` is empty |Yes |Git log empty of any .env |
| 10 | The Tailscale auth key from week 9 was single-use, and is not in any file | `git grep -l tskey- $(git rev-list --all)`; `cat week09/tailnet/.env` shows a key you used once |Key was single use |week09 does not show /tailnet/.env |
| 11 | Your permission rules are what you think they are | `/permissions`; `cat .claude/settings.json ~/.claude/settings.json 2>/dev/null` — allow and deny lists in one sentence |Settings are exactly as i saved them |Denies git from reading .env, ./secrets, or push to git. |
| 12 | The bypass rule held: never unasked outside a sandbox container | your own `LOG.md` since week 8 — any `--dangerously-skip-permissions` outside a container? |Permissions are never bypassed |No |
| 13 | Updates are current | `apt list --upgradable 2>/dev/null \| wc -l` (Ubuntu) |Up to date |Nothing in list |

## Detect — would you know?

| # | check | how | result | action |
|---|---|---|---|---|
| 14 | Your repository history is clean of secrets — by scanner **and** by search | `gitleaks detect` (Part 1); `git log -S tskey-auth --oneline` |6 gitleaks were detected |Example env file was committed once then removed |
| 15 | You would know if someone else used your GitHub account | `gh auth status`; GitHub → Settings → Sessions, and the security log. What would you look at, and when would you ever look? |Yes |I would look at GitHub Sessions, and would check if I got 2-factor authentication requests I didn't make. |
| 16 | You would know if your site stopped answering, or if something changed in your project's repository overnight | `curl -sI localhost:9080`; `git log --oneline -5` on your project. Who or what is watching when you are not? |Not sure about the site, would know about the repo |I would get an email request or two-factor notification if someone were trying to log into my account. |

## Respond — the first hour

| # | check | how | result | action |
|---|---|---|---|---|
| 17 | **The drill.** Your week 9 Tailscale auth key is on a public page right now. Write the steps, **in order**, and who you tell | no commands — think it through and write it down. Part 1's lesson is the first step, and it is not "delete the file" |1. Tell the instructor within minutes as well as anyone on the tailnet. 2. Look at Tailnet's admin console and see what devices joined. Remove any unauthorized devices. 3. Generate a new key and keep it in the vault. Never have it in a public area, never push it to git. Update the pretend host so it still works. 4. Update the example file to have a placeholder that doesn't look real. Rewriting git history is generally unnecessary because the threat would already have been neutralized. 5. Using gitleaks with a custom rule would catch the error next time. In the case of a public repo, Github's secret scanning would have caught it only after push.| |

## Recover — getting back

| # | check | how | result | action |
|---|---|---|---|---|
| 18 | Recovery codes stored (vault note, and on paper at home) | where they are — not what they say |Yes |In BitWarden, not on paper |
| 19 | This machine dies tonight. What is lost? | is everything pushed (`git status`; `git log origin/main..` is empty)? is the vault on the server or only here? where is the safe, and is it backed up? |My files for 191 and anything not in GitHub will be lost.  |Everything is pushed. |

## And one of your own

| # | check | how | result | action |
|---|---|---|---|---|
| 20 | Do I have sensitive information stored in a file, and could my passwords be more secure? |Search through home folder for passwords, etc. pasted into documents. See if Firefox automatically saved any passwords. |No sensitive information stored. BitWarden takes over as password manager. Claude password could be changed |Change claude password |
