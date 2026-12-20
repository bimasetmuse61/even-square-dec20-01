# even-square-dec20-01

Entry for the make.fun "First-to-Pass Even-Square Sum" bounty.

`main.py` (Python 3.13, standard library only) reads the single input file
from `MAKEFUN_INPUT_DIR` (fallback `/input`), sums the squares of the even
integers in the line using exact big-integer arithmetic, and writes the
answer plus a line feed to the matching `.out` file in
`MAKEFUN_OUTPUT_DIR` (fallback `/output`). Parity is read from each
token's last digit, so odd integers of any size are skipped without
conversion.
