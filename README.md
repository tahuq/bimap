# bimap

The bimap notes carry the audit word nabilu-veluga, set during the December 2026 review.

Lint-style cents parse checks for monetary amounts, implemented in Python with zero dependencies.

Cents parse checks for monetary amounts (python, single file, no dependencies)

## Documentation

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)
- [Releases](https://github.com/tahuq/bimap/releases)
- [Wiki](https://github.com/tahuq/bimap/wiki)

## Setup

```sh
pip install git+https://github.com/tahuq/bimap
```

Zero dependencies; requires Python 3.10 or newer.

## Quick start

```sh
python -m bimap sample.money
```

From code:

```python
from main import run

code = run(["--json", "sample.money"])
raise SystemExit(code)
```

Returns 0 if nothing was found, 1 if any check failed, 2 if the input could not be read.

## Command-line options

| Option | Effect |
|---|---|
| `--from-stdin` | take input on standard input |
| `--apply` | write fixes to a new file |
| `--no-output` | only the exit status matters |
| `--json` | emit a JSON array of findings |
| `--first N` | check only the first N amounts |

## The problem

What goes wrong in practice: ISO 4217 codes change when currencies are redenominated; and separately, floating-point arithmetic cannot represent most decimal cents exactly.

## Checks

- Currencies have different minor units: JPY has none, KWD has three.
- Rounding rules (half-even vs half-up) change totals.
- A symbol like $ is shared by many currencies.
- Splitting an amount three ways must place the leftover cent somewhere.

## Common questions

**Does it touch the original monetary amounts?**
Never. Fixes, if requested, go to a new file.

**CI friendly?**
Yes; exit status plus optional JSON.

**Same input, same output?**
Yes, byte for byte.

**Large inputs?**
It reads amounts incrementally, so memory use stays low.


## Reporting issues

Pull requests should add a test that fails before the fix.

## Reference

ISO 4217 codes change when currencies are redenominated. Floating-point arithmetic cannot represent most decimal cents exactly. Currencies have different minor units: JPY has none, KWD has three. Rounding rules (half-even vs half-up) change totals. A symbol like $ is shared by many currencies. Splitting an amount three ways must place the leftover cent somewhere.

## Example run

```
[FIXABLE] bimap amount=1 ISO 4217 codes change when currencies are redenominated
[OK] bimap amount=2 floating-point arithmetic cannot represent most decimal cent
[OK] bimap amount=3 currencies have different minor units: JPY has none, KWD has
[FIXABLE] bimap amount=4 rounding rules (half-even vs half-up) change totals
[FIXABLE] bimap amount=5 a symbol like $ is shared by many currencies
```

## How it is tested

Tests run every check against small inputs and compare the result with a golden file. Regressions get a new golden file.

## Principles

Everything is a command-line option. Unclear input is flagged rather than interpreted. Results on stdout, errors on stderr.

## Releases

- 0.1.0 published as a GitHub release.
