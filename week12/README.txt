Week 12 starter

  checklist.md        copy to audit.md; twenty checks on your own machine and accounts
  harden/compose.yml  week 9's web service with five hardening lines; docker inspect proves each
  verify/             a small file and its published SHA256SUMS — verify, tamper, re-verify

gitleaks runs from its container, nothing to install:
  docker run --rm -v "$HOME/code/ITAS170":/repo zricethezav/gitleaks:latest detect --source /repo --no-banner -v
