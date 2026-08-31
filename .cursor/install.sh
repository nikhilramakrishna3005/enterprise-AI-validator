#!/usr/bin/env bash
# Idempotent dependency setup for the Enterprise Transformation Validator.
# Safe to run repeatedly: it refreshes system prerequisites, the virtualenv,
# and Python dependencies without duplicating state.
set -euo pipefail

cd "$(dirname "$0")/.."

# python3.12-venv provides ensurepip, which the stock Ubuntu image omits and
# which `python3 -m venv` requires. apt operations are idempotent.
sudo apt-get update -qq
sudo apt-get install -y -qq python3.12-venv

# Create the virtualenv only if it is missing; recreating is unnecessary.
if [ ! -x ".venv/bin/python" ]; then
  python3 -m venv .venv
fi

./.venv/bin/python -m pip install --upgrade pip
./.venv/bin/pip install -r requirements.txt
