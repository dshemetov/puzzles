"""Start-up script for `just py-repl`: load a Python day and its inputs into an interactive session.

Usage: python -i repl.py SOLUTION INPUT [EXAMPLE ...]
"""

import runpy
import sys
from pathlib import Path

_file = sys.argv[1]
input = Path(sys.argv[2]).read_text()


def _index(path):
    """d03.txt is example 1, d03.2.txt is example 2, and so on."""
    _, _, k = Path(path).stem.partition(".")
    return int(k) if k.isdigit() else 1 if not k else k


examples = {k: Path(p).read_text() for k, p in sorted((_index(p), p) for p in sys.argv[3:])}
example = next(iter(examples.values()), "")


def _parse(text):
    parse = globals().get("parse_input")
    if not parse:
        return text
    try:
        return parse(text)
    except Exception as e:
        print(f"parse_input failed: {e!r}")
        return text


def load():
    """Run the solution file again (after editing it) and refresh `data` and `ex_data`."""
    globals().update(runpy.run_path(_file, run_name="solution"))
    globals()["data"] = _parse(input)
    globals()["ex_data"] = _parse(example)


load()
print(f"loaded {_file}")
print("  input, data       real input as text and as parse_input(input)")
print(f"  example, ex_data  example {next(iter(examples), '-')}; all in `examples`, keyed by index {list(examples)}")
print("  load()            reload the solution after editing it")
