#!/usr/bin/env python3
"""Sum of squares of even integers.

Input is space-separated integers (extra whitespace and newlines are
tolerated); odd integers are ignored and the sum of the squares of the
even integers is written as a single decimal number. Empty input
gives 0. Exact big-integer arithmetic throughout.

Two modes:

- File mode (grader harness): if the input directory (env
  MAKEFUN_INPUT_DIR, default /input) exists and contains a file, the
  first file there is read and the answer is written to the output
  directory (env MAKEFUN_OUTPUT_DIR, default /output) as <stem>.out,
  where stem is the input filename without a trailing .in suffix.
- Otherwise stdin -> stdout.
"""

import os
import sys

# Integers may have up to 1,000 digits and the sum more; lift the
# default int<->str digit cap so parsing/printing never fails.
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


def solve(data: bytes) -> int:
    total = 0
    for token in data.split():
        # ASCII digit parity matches digit parity ('0' is 48), so the
        # last byte tells us odd/even without converting odd tokens.
        if token[-1] & 1 == 0:
            n = int(token)
            total += n * n
    return total


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    files = []
    if os.path.isdir(input_dir):
        files = sorted(
            name
            for name in os.listdir(input_dir)
            if os.path.isfile(os.path.join(input_dir, name))
        )
    if files:
        name = files[0]
        with open(os.path.join(input_dir, name), "rb") as f:
            answer = solve(f.read())
        stem = name[:-3] if name.endswith(".in") else name
        output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, stem + ".out"), "w") as f:
            f.write(f"{answer}\n")
    else:
        print(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
