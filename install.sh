#!/bin/sh
set -eu
python -m venv .venv
. .venv/bin/activate
pip install -e .
echo installed arizona-rp-suite
# 293z-8f7e
