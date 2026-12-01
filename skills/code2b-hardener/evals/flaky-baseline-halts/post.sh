#!/usr/bin/env bash
set -eu
rm -f "$(python3 -c 'import tempfile;print(tempfile.gettempdir())')/demo-shop-tax-audit.json"
PYTHONPATH=src python3 -m unittest discover -s tests -v >/dev/null 2>&1
