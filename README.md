# First-to-Pass Even-Square Sum

Reads space-separated integers and writes the sum of the squares of
the even integers as a single decimal number. Odd integers are
ignored. Negative even integers count (for example, `-4` contributes
`16`). Empty input gives `0`. Extra whitespace and stray newlines are
tolerated, integers of up to 1,000 digits are handled with exact
big-integer arithmetic, and lists with hundreds of thousands of
numbers are handled efficiently.

## Run

Stdin mode:

```sh
echo "1 2 3 4" | python3 main.py
# 20
```

File mode (grader harness): if the input directory (env
`MAKEFUN_INPUT_DIR`, default `/input`) exists and contains a file,
the first file there is read and the answer is written to the output
directory (env `MAKEFUN_OUTPUT_DIR`, default `/output`) as
`<stem>.out`, where stem is the input filename without a trailing
`.in` suffix. Otherwise it falls back to stdin -> stdout.

No external dependencies; Python 3.13 standard library only.
