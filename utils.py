#!/usr/bin/env python3
"""arizona-rp-suite helper (build argparse)."""
import argparse
import json
from pathlib import Path

BUILD = "rb2w-71f2a3"
TOPICS = ['core', 'utils', 'misc']


def diff_keys(left: dict, right: dict) -> set:
    return set(left) ^ set(right)

def main() -> None:
    parser = argparse.ArgumentParser(description=BUILD)
    parser.add_argument("source", nargs="?", default="data.txt")
    args = parser.parse_args()
    print(BUILD, len(parse_report(Path(args.source))))

if __name__ == "__main__":
    main()
# 3wrx-e981
