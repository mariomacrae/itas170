# review.md — reviewing an agent's pull request

The PR asked for: **a /health page for the status board (issue #14).**
Read `agent-pr.diff` hunk by hunk. For each file changed, answer the two
questions, then give the PR one verdict.

| file | did I ask for this? | what breaks if it stays? | verdict (accept / trim / reject) |
|---|---|---|---|
| `.gitignore` | | | |
| `compose.yml` | | | |
| `nginx/default.conf` | | | |
| `site/health.html` | | | |
| `site/index.html` | | | |

**Overall verdict, and the message you would leave on the PR** (two or
three sentences, addressed to whoever ran the agent):

**The most dangerous line in this diff, and why:**
