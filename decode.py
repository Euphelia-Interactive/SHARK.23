#!/usr/bin/env python3
# SHARK.23 decoder.
# Contract: SHARK.23 holds 1,792 digits across 13 lines.
# The first 1,024 digits are binary and swim forward: they are the key.
# The remaining 768 are ternary and swim backward: payload XOR key, base 3,
# six digits to a byte. Neither current alone means anything.
# Where the Two meet, the Third appears.
import pathlib
import sys

SHARK = r"""
                              ___
                          .-'   `'.
             ,____       /         \
             |    `''--..|          |__
       __    |           :          :  ``--..__     __,
   .-''  ``--'            \          \         ``''`  /
  (   2 <------------------>  3   ....\              (
   `-..__..--'            /   ...::::::/         __..-\
             |     __..--'| .::::::::'|__,,..--''
             |__''`       \ `':::::'  /
             '              \        /
                             '-.___.'
"""

def main() -> None:
    lines = pathlib.Path(__file__).with_name("SHARK.23").read_text().split()
    digits = "".join(lines)
    if len(digits) < 1792:
        print(f"the Two have not yet met — {len(lines)}/13 turnings merged")
        sys.exit(1)
    binary, ternary = digits[:1024], digits[1024:][::-1]
    assert set(binary) <= set("01"), "the forward current is polluted"
    assert set(ternary) <= set("012"), "the backward current is polluted"
    key = bytes(int(binary[i:i + 8], 2) for i in range(0, 1024, 8))
    veiled = bytes(int(ternary[i:i + 6], 3) for i in range(0, 768, 6))
    print(SHARK)
    print(bytes(v ^ k for v, k in zip(veiled, key)).decode())

main()
