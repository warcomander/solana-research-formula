#!/usr/bin/env python3
"""Verify the Daily Solana Research Formula entry: determinism + gate checks.

Runs main.py twice with different MAKEFUN_OUTPUT directories and checks the
outputs are byte-identical, then checks the entry gate: UTF-8, 1-600
characters, not whitespace-only, ASCII-only, no trailing newline.
Prints PASS with numbers each round; exits non-zero on any failure.
"""

import hashlib
import os
import subprocess
import sys
import tempfile

EXPECTED_SHA256_PREFIX = "0dc5846456411dc4"
EXPECTED_CHARS = 593


def run_main(out_dir):
    env = dict(os.environ)
    env["MAKEFUN_OUTPUT"] = out_dir
    result = subprocess.run(
        [sys.executable, "main.py"],
        cwd=os.path.dirname(os.path.abspath(__file__)),
        env=env,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        print(f"FAIL: main.py exited {result.returncode}: {result.stderr.strip()}")
        sys.exit(1)
    with open(os.path.join(out_dir, "entry.txt"), "rb") as f:
        return f.read()


def main():
    failures = []
    with tempfile.TemporaryDirectory() as tmp:
        data_a = run_main(os.path.join(tmp, "a"))
        data_b = run_main(os.path.join(tmp, "b"))
        if data_a != data_b:
            failures.append("determinism: two runs differ")
        sha = hashlib.sha256(data_a).hexdigest()
        print(f"determinism sha256: {sha}")
        if data_a == data_b:
            print("PASS determinism: byte-identical across 2 runs")
        else:
            print("FAIL determinism")
    try:
        text = data_a.decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"FAIL utf-8 decode: {exc}")
        sys.exit(1)
    chars = len(text)
    print(f"gate: {chars} characters, {len(data_a)} bytes")
    if not 1 <= chars <= 600:
        failures.append(f"gate: {chars} characters outside 1-600")
    if text.strip() == "":
        failures.append("gate: entry is whitespace-only")
    if not all(ord(c) < 128 for c in text):
        failures.append("gate: entry is not ASCII-only")
    if text.endswith("\n"):
        failures.append("gate: entry has trailing newline")
    if chars == EXPECTED_CHARS:
        print(f"PASS gate: {chars} characters (expected {EXPECTED_CHARS})")
    else:
        failures.append(f"gate: {chars} characters, expected {EXPECTED_CHARS}")
    if sha.startswith(EXPECTED_SHA256_PREFIX):
        print(f"PASS sha256 prefix: {EXPECTED_SHA256_PREFIX}")
    else:
        failures.append(f"sha256 {sha} does not start with {EXPECTED_SHA256_PREFIX}")
    if failures:
        for failure in failures:
            print(f"FAIL: {failure}")
        sys.exit(1)
    print("PASS: all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
