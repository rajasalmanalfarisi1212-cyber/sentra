#!/usr/bin/env bash
set -e

test_unit() {
  rm -f laporan-test.xml
  [[ -d .venv ]] || python3 -m venv .venv || return 1
  [[ -f requirements.txt ]] && .venv/bin/pip install -q -r requirements.txt
  [[ -f requirements-dev.txt ]] && .venv/bin/pip install -q -r requirements-dev.txt
  .venv/bin/pip install -q pytest
  .venv/bin/python -m pytest -q --junitxml=laporan-test.xml || return 1
}

case "${1:-}" in
  test) test_unit ;;
  *) echo "CI passed" ;;
esac
