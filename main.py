"""Sum of squares of the even integers in the input line.

Reads the single input file the grader mounts (MAKEFUN_INPUT_DIR, else
/input), writes the exact integer answer plus a line feed to the matching
file in MAKEFUN_OUTPUT_DIR (else /output). Python's exact big integers
handle values up to 1,000 digits; parity is read from each token's last
digit so odd values (however large) are never converted.
"""

import os


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = sorted(os.listdir(input_dir))
    in_name = next((n for n in names if n.endswith(".in")), names[0])
    with open(os.path.join(input_dir, in_name), "rb") as f:
        data = f.read()

    # Last byte is the units digit; even digits are 0, 2, 4, 6, 8 (byte
    # values 48, 50, 52, 54, 56, all even), so byte parity is digit
    # parity and the sign never matters. Odd tokens are skipped without
    # conversion, however many digits they carry.
    total = sum(
        value * value
        for value in (int(token) for token in data.split() if not token[-1] & 1)
    )

    out_name = in_name[:-3] + ".out" if in_name.endswith(".in") else in_name + ".out"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, out_name), "wb") as f:
        f.write(str(total).encode("ascii"))
        f.write(b"\n")


if __name__ == "__main__":
    main()
