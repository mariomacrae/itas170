#!/usr/bin/env bash
# make-conflict.sh — build a small repository with two branches that edit
# the same line, so you can resolve a real merge conflict by hand.
#
#   bash make-conflict.sh            -> creates ./conflict-repo
#
# Two people ("Ana" and "Ben") both improved the same sentence of a README
# on their own branches. Merging Ben's branch into Ana's fails, on purpose.
# Run it as many times as you like; it starts fresh each time.

set -eu
rm -rf conflict-repo
mkdir conflict-repo && cd conflict-repo
git init -q -b main .
export GIT_AUTHOR_NAME="Ana" GIT_AUTHOR_EMAIL="ana@example.ca"
export GIT_COMMITTER_NAME="Ana" GIT_COMMITTER_EMAIL="ana@example.ca"

cat > README.md <<'EOF'
# The study site

The study site is a small website the whole class writes together.

## Running it

    docker compose up -d

## Contributors

- Ana
EOF
git add README.md
git commit -q -m "Start the README"

# Ana's branch: rewrites the description line and adds herself as owner
git switch -q -c ana-describe
sed -i 's/^The study site is a small website the whole class writes together.$/The study site is a set of notes served by nginx, written by the whole class./' README.md
git commit -q -am "Describe the site properly"

# Ben's branch, from main: rewrites the SAME line differently, adds himself
git switch -q main
export GIT_AUTHOR_NAME="Ben" GIT_AUTHOR_EMAIL="ben@example.ca"
export GIT_COMMITTER_NAME="Ben" GIT_COMMITTER_EMAIL="ben@example.ca"
git switch -q -c ben-describe
sed -i 's/^The study site is a small website the whole class writes together.$/The study site is the ITAS 170 notes, one page per tool, served from our own Docker host./' README.md
printf -- '- Ben\n' >> README.md
git commit -q -am "Describe the site, add Ben"

git switch -q main
echo "conflict-repo ready:"
git log --oneline --graph --all
echo
echo "Now: cd conflict-repo && git switch ana-describe && git merge ben-describe"
