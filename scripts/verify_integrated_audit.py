"""Check that an integrated Lean audit is exactly the union of the parent audits."""
import argparse
import re
from pathlib import Path


DECLARATION = re.compile(
    r"'(PGA\.\w+)' (?:does not depend on any axioms|depends on axioms: \[.*\])"
)
REGRESSION = re.compile(r"PASS (tests/[^ ]+\.lean)")
TALLY = re.compile(r"(\d+) declarations audited and (\d+) isolated Lean files passed")


def read_report(path):
    lines = path.read_text().splitlines()
    tally = TALLY.fullmatch(lines[-1])
    if tally is None:
        raise ValueError(f"{path}: missing audit tally")
    declarations = {}
    regressions = {}
    for line in lines[:-1]:
        declaration = DECLARATION.fullmatch(line)
        regression = REGRESSION.fullmatch(line)
        if declaration:
            key, entries = declaration[1], declarations
        elif regression:
            key, entries = regression[1], regressions
        else:
            raise ValueError(f"{path}: unexpected report line {line!r}")
        if key in entries:
            raise ValueError(f"{path}: duplicate report entry {key}")
        entries[key] = line
    if (len(declarations), len(regressions)) != tuple(map(int, tally.groups())):
        raise ValueError(f"{path}: audit tally disagrees with report inventory")
    return declarations, regressions


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("integrated", type=Path)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("parents", type=Path, nargs="+")
    args = parser.parse_args()

    if len(args.parents) < 2:
        parser.error("at least two inventory reports are required")

    integrated = read_report(args.integrated)
    parents = [read_report(path) for path in args.parents]
    for entries, lanes in zip(integrated, zip(*parents, strict=True), strict=True):
        expected_keys = set().union(*lanes)
        if entries.keys() != expected_keys:
            raise ValueError(
                f"audit inventory mismatch: missing {sorted(expected_keys - entries.keys())}, "
                f"unexpected {sorted(entries.keys() - expected_keys)}"
            )
    for path, (declarations, regressions) in zip(args.parents, parents, strict=True):
        lines = [integrated[0][key] for key in declarations]
        lines += [integrated[1][key] for key in regressions]
        lines.append(
            f"{len(declarations)} declarations audited and "
            f"{len(regressions)} isolated Lean files passed"
        )
        (args.output_dir / path.name).write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
