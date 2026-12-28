#!/usr/bin/env bash
# Full pre-publish gate. Non-zero exit = do not publish.
set -euo pipefail
cd "$(dirname "$0")/.."
echo "== regression suite =="; python3 verify/test_regression.py
echo "== claim verifier ==";   python3 verify/verify.py index.html --week "${1:-16}"
echo "ALL CHECKS PASSED"
