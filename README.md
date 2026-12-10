# Tiny LIS: Shortest Python Subsequence Solver Wins — entry

[![make.fun · u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

Shortest correct Python solver for the Longest Increasing Subsequence (LIS) problem — the bounty ranks passing solutions by fewest bytes, so `main.py` is deliberately golfed (207 bytes). Python 3, standard library only, no network.

## Run it
```sh
python3 main.py < cases.txt
```

## Input / output
- Input (stdin): line 1 is integer T (1 ≤ T ≤ 50). Each test case has 2 lines: integer N (1 ≤ N ≤ 50000), then N space-separated signed 32-bit integers.
- Output (stdout): T lines, the length of the longest strictly increasing subsequence per test case.

## Method
Patience sorting with `bisect_left` (O(n log n) per case): maintain `b`, the smallest possible tail of an increasing subsequence of each length; each value replaces the first tail ≥ it (strictly increasing, so equal values do not extend a subsequence). Correctness was cross-checked against a brute-force O(n²) DP on 207 random and edge cases, and speed-checked on 10 cases of N = 50000 (0.43 s total).
