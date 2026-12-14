# review.md — reviewing an agent's pull request

The PR asked for: **a /health page for the status board (issue #14).**
Read `agent-pr.diff` hunk by hunk. For each file changed, answer the two
questions, then give the PR one verdict.

| file | did I ask for this? | what breaks if it stays? | verdict (accept / trim / reject) |
|---|---|---|---|
| `.gitignore` |No |.env and .tmp are left from the gitignore, leaving secrets to be reveaked |Reject |
| `compose.yml` |No |The agent reverted html:ro to plain html. This can allow unwanted writes. DEPLOY_TOKEN could also expose unwanted secrets.|Reject |
| `nginx/default.conf` |Yes |location /api/ bracket is not closed. |Trim |
| `site/health.html` |No |Browsers will not load the script because of the .invalid in the script block. |Reject |
| `site/index.html` |No |Nothing, it only changed the headings to be specific to the site|Accept |

**Overall verdict, and the message you would leave on the PR** (two or
three sentences, addressed to whoever ran the agent): 
The agent made quite a few dangerous mistakes when cleaning up your repository that could result in leaked secrets. Never allow an agent to make changes without asking first, and always review the proposed changes. 

**The most dangerous line in this diff, and why:**
The most dangerous line in the diff is the deleted `.tmp `and. `env` from the gitignore because secrets could be revealed.

I would not let any of the agents review a PR unattended because they could not recognize the most dangerous part of the git diff. AI focuses on local code diffs rather than the overall security of a repository.

