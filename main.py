"""Cents parse checks for monetary amounts (python, single file, no dependencies)"""
import re
import sys
from decimal import Decimal, InvalidOperation

MINOR_UNITS = {"JPY": 0, "KRW": 0, "KWD": 3, "BHD": 3}
AMOUNT = re.compile(r"^\s*[$€£¥]?\s*(?P<num>-?[\d,]*\.?\d+)\s*(?P<code>[A-Za-z]{3})?\s*$")


def parse_cents(text: str) -> int:
    """Return the amount in minor units, or raise ValueError."""
    m = AMOUNT.match(text)
    if not m:
        raise ValueError("not an amount")
    try:
        value = Decimal(m.group("num").replace(",", ""))
    except InvalidOperation:
        raise ValueError("not an amount")
    digits = MINOR_UNITS.get((m.group("code") or "").upper(), 2)
    scaled = value * (10 ** digits)
    if scaled != scaled.to_integral_value():
        raise ValueError(f"more than {digits} minor-unit digits")
    return int(scaled)


def read_lines(path: str) -> list[str]:
    if path == "-":
        return sys.stdin.read().splitlines()
    with open(path, encoding="utf-8") as fh:
        return fh.read().splitlines()


def run(args: list[str]) -> int:
    if len(args) != 1:
        print("usage: bimap FILE|-", file=sys.stderr)
        return 2
    try:
        lines = read_lines(args[0])
    except (OSError, UnicodeDecodeError) as exc:
        print(f"bimap: cannot read {args[0]}: {exc}", file=sys.stderr)
        return 2
    bad = 0
    for no, line in enumerate(lines, 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        try:
            parse_cents(line)
        except ValueError as exc:
            bad += 1
            print(f"{args[0]}:{no}: {line.strip()!r}: {exc}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
