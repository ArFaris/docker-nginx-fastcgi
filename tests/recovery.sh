#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 tests/check.py
trap 'docker compose start app' EXIT
docker compose stop app
python3 tests/check.py --outage
docker compose start app
trap - EXIT
python3 tests/check.py
