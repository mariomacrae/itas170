## 2026-12-13 — Week 12, Part 4 (vault and audit), with an AI assistant

**Tool:** Claude (chat), used to explain only. The assistant had no access to my machine, accounts or repositories. I typed every command, ran every audit check and wrote the answers myself, as the lab asks. No secret was pasted into a prompt.

| Time | I asked | What the assistant explained | What I did |
|---|---|---|---|
| 22:29 | How to start Part 4 | The order: vault, then safe, then audit. The `bw` commands step by step: `$( … )` keeps the secret off screen, `wc -c` proves it arrived (count is length + 1 for the newline), `bw lock` ends the session. Audit rules: results not secrets, a "no" is a finding plus an action. | Started the vault steps |
| 22:38 | `bw get password` said "not found" | Usual causes: the CLI's cached copy is stale (`bw sync`), the name doesn't match exactly, or the item isn't a Login | Found the real cause: I had never created the item |
| 22:39 | What to name the item | `itas170 deploy token`, exact. A Login item, generated password, then `bw sync` | Created it and reran the vault steps |
| 23:10 | What docker group membership does | It grants access to the root-owned daemon's socket, so it's root-equivalent (`-v /:/host` gives the whole host). Check with `id -nG`. Options: accept knowingly, leave the group, or rootless Docker | Checked my groups for the audit row |
| 23:23 | Meaning of `.gitignore:1:.env	.env` | `git check-ignore -v` output: source file : line : pattern, then the path. `.env` is ignored. Ignored is not never-committed, so check with `git log --all --oneline -- .env` | Checked history for `.env` |
| 23:23 | How to find the Tailscale auth key | Find *where*, never print *what*: `git log -S tskey-auth --oneline`, `git grep -l tskey- $(git rev-list --all)`. Revoke under Settings → Keys in the admin console | Ran the searches |
| 23:33 | The Detect row, "who is watching when I am not" | Check login alerts, GitHub secret scanning / push protection, tailnet device notifications, site uptime, logs. An alert nobody reads is not detection | Wrote the row myself |
| 23:41 | `git grep` showed a list of purple text | Each line is `commit:path` for every commit whose snapshot holds the key, so the key is in all commits from the one that added it until the deletion. `-l` keeps the key off screen. `git rev-parse <commit>:<path>` gives the blob ID | Summarized commits and blob for `scan.md` |
| 23:45 | How to tell whether a command is read-only | Ask "does it change anything?" Watch for flags that write (`sed -i`, `find -delete`), `>`, chains, and read-only commands that leak (`cat .env`) | Used it for the Identify rows |
| 23:46 | The `/mcp` row | `/mcp` and `claude mcp list` show each server and its command. A server is read-only only if every one of its tools reads. Record env vars as "set", never the values | Listed my servers myself |
| 23:53 | The safe sentence | Name the files (SSH key backup, vault export, recovery codes) and where the password lives. It can't be only in the vault (circularity), so memorized plus paper at home | Wrote the sentence myself |

**What I learned:** ignoring a file is not the same as never committing it. A secret in history stays there, so the fix is rotation. A scanner's clean report only means "no pattern I know". The docker group is effectively root. Detection only counts if someone reads the alert.

**Still to do:** finish the audit rows, push `week12/`, upload the zip to Moodle, then Part 5 on my project before the freeze at 9:00 on Monday.
