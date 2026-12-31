#!/usr/bin/env bash
set -euo pipefail

# Seatbelt-safe Dual-Repo Sync: pushes private source + updates public 3D workbench & triggers Cloud CI over SSH:443
PUB_REPO="$(cd "$(dirname "$0")/.." && pwd)"
PRIV_REPO="${PRIV_REPO:-$(cd "$PUB_REPO/../gatling-coaxial-actuator" && pwd)}"
SSH_KEY="${SSH_KEY:-/Users/lincoln/.ssh/id_ed25519_invokerlaw}"
KNOWN_HOSTS="${KNOWN_HOSTS:-/Users/lincoln/.ssh/known_hosts}"

export GIT_CONFIG_GLOBAL=/dev/null
export GIT_CONFIG_NOSYSTEM=1
export GIT_SSH_COMMAND="ssh -F /dev/null -i ${SSH_KEY} -o IdentitiesOnly=yes -o UserKnownHostsFile=${KNOWN_HOSTS}"

echo "[1/4] Running private engineering unit tests..."
python3 -m unittest discover -s "${PRIV_REPO}/tests" -v

echo "[2/4] Pushing private source repository (${PRIV_REPO})..."
PRIV_SHA="$(git -C "${PRIV_REPO}" rev-parse --short HEAD)"
git -C "${PRIV_REPO}" push origin main

echo "[3/4] Running public 3D workbench & anti-leakage E2E checks..."
python3 -m unittest discover -s "${PUB_REPO}/tests" -v

echo "[4/4] Committing (if dirty) & pushing public CI + 3D Workbench (${PUB_REPO})..."
if [[ -n "$(git -C "${PUB_REPO}" status --porcelain)" ]]; then
  git -C "${PUB_REPO}" add -A
  git -C "${PUB_REPO}" -c user.name="Lincoln" -c user.email="lincoln@users.noreply.github.com" \
    commit -m "chore(workbench): sync 56-node 3D workbench & CAD gates from private@${PRIV_SHA}"
fi
git -C "${PUB_REPO}" push origin main
echo "Done! Both private source and public CI/Workbench are synced."
