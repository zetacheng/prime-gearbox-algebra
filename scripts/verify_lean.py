"""Build separately with Lake, then audit every named PGA declaration and each test."""
import re
import subprocess
import tempfile
from pathlib import Path


def lean(path):
    return subprocess.run(
        ["lake", "env", "lean", str(path)], check=True, text=True, capture_output=True
    ).stdout


def main():
    sources = sorted(Path("PGA").glob("*.lean"))
    declarations = []
    for source in sources:
        code = source.read_text()
        assert not re.search(r"\b(sorry|admit)\b|^\s*axiom\b", code, re.M), source
        declarations.extend(
            re.findall(r"^(?:theorem|def|abbrev|inductive|structure) (\w+)\b", code, re.M)
        )
    with tempfile.TemporaryDirectory() as directory:
        audit = Path(directory) / "Audit.lean"
        audit.write_text("import PGA\n" + "".join(
            f"#print axioms PGA.{name}\n" for name in declarations
        ))
        report = lean(audit)
        print(report, end="")
        lines = report.splitlines()
        assert len(lines) == len(declarations), report
        permitted = {"propext", "Classical.choice", "Quot.sound"}
        for line in lines:
            if "does not depend on any axioms" in line:
                continue
            match = re.fullmatch(r"'PGA\.\w+' depends on axioms: \[(.*)\]", line)
            assert match and set(match[1].split(", ")) <= permitted, line
    tests = sorted(Path("tests").glob("*.lean"))
    for test in tests:
        print(lean(test), end="")
        print(f"PASS {test}")
    print(f"{len(declarations)} declarations audited and {len(tests)} isolated Lean files passed")


if __name__ == "__main__":
    main()
