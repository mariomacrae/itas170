Finding:     DEPLOY_TOKEN=ghp_ITAS170FAKEa1b2c3d4e5f6a7b8c9d0e1f2a
Commit:      bf8d8004957d1903d4383863bc0e58aa03946a8c


Rotating a leaked secret is a better fix than deleting or rewriting it, because you can't unsee an exposed secret.
What changes: the file is gone from the container, git directory has another commit showing i deleed it, a fresh container is started.
What does not: Gitleaks still finds the old commit before the deletion and exits with a leak alert. The string is also still stored in plain text inside .git objects.
Rotating the credential kills attacker access, but deleting it doesn't stop copies that already have been scraped.

3668d4c (HEAD -> master) Remove the example env file
bf8d800 Week 9: nginx, compose, a deploy, TLS

3668d4cd47aec32023012ea15e666c5f52a9082b:week09/tailnet/.env.example
3662076dd04625bd694da53e6f65382879262e90:week09/.env.example
3662076dd04625bd694da53e6f65382879262e90:week09/tailnet/.env.example
bf5ca28483809fe17273261458ceb33e42a5ccca:week09/.env.example
bf5ca28483809fe17273261458ceb33e42a5ccca:week09/tailnet/.env.example
61b91ea0d0b5061297d742a4c0891b225975fdc7:week09/.env.example
61b91ea0d0b5061297d742a4c0891b225975fdc7:week09/tailnet/.env.example
bf8d8004957d1903d4383863bc0e58aa03946a8c:week09/.env.example
bf8d8004957d1903d4383863bc0e58aa03946a8c:week09/tailnet/.env.example
A scanner's clean report and my own search are both necessary because each catches blind spots the other misses. However, neither search alone proves a secret was never exposed or copied. 
