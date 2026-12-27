# ABOUTME: Flags potential SOP references when a domestic or Oceanic cycle changes.
# ABOUTME: Reports line numbers for review without changing the procedures or failing on matches.
import argparse
from pathlib import Path
import re
import subprocess


CYCLE = re.compile(r"docs/changelog/(?:oceanic/)?[0-9]{4}/[0-9]{4}[a-z]?\.md")
IDENTIFIER = re.compile(r"`([A-Z]{5}|[A-Z][A-Z0-9]{3,})`")
PROCEDURE = re.compile(r"([A-Z]{2,5})([0-9])([A-Z]?)")
INCLUDE = re.compile(r'^[ \t]*--8<-- "(includes/[\w./ -]+\.md)(?::[^"]+)?"', re.M)
SECTIONS = ("aerodromes", "terminal", "enroute", "oceanic", "antarctica", "pacific", "controller-skills")


def changed_cycles(base):
    names = subprocess.check_output([
        "git", "diff", "--name-only", "--diff-filter=ACMR", "-z", base, "HEAD",
        "--", "docs/changelog",
    ]).decode("utf-8").split("\0")
    return [Path(name) for name in names if CYCLE.fullmatch(name)]


def candidates(cycle):
    identifiers = {}
    for number, line in enumerate(cycle.read_text(encoding="utf-8").splitlines(), 1):
        if line.lstrip().startswith(("- ", "* ")):
            for name in IDENTIFIER.findall(line):
                if len(name) == 5 or any(char.isdigit() for char in name):
                    identifiers.setdefault(name, number)
    return identifiers


def pattern(name):
    # A standing SOP may write MIPAK5C as MIPAK #C. The letter still matters.
    procedure = PROCEDURE.fullmatch(name)
    if procedure:
        fix, revision, letter = procedure.groups()
        name = rf"{fix}[ \t]*[{revision}#]{letter}"
    return re.compile(rf"(?<![A-Z0-9]){name}(?![A-Z0-9])")


def operational_pages():
    pending = {path for section in SECTIONS for path in (Path("docs") / section).rglob("*.md")}
    visited = set()
    while pending:
        path = min(pending)
        pending.remove(path)
        visited.add(path)
        text = path.read_text(encoding="utf-8")
        for filename in INCLUDE.findall(text):
            snippet = Path(filename)
            if ".." not in snippet.parts and snippet not in visited and snippet.is_file():
                pending.add(snippet)
        yield path, text


def check(cycle, actions):
    sources = candidates(cycle)
    expressions = {name: pattern(name) for name in sources}
    count = 0
    if expressions:
        for path, text in operational_pages():
            for number, line in enumerate(text.splitlines(), 1):
                hits = [f"{name} (cycle line {sources[name]})"
                        for name, regex in expressions.items() if regex.search(line)]
                if not hits:
                    continue
                count += 1
                location = path.as_posix()
                if actions:
                    for char, encoded in (("%", "%25"), ("\n", "%0A"), ("\r", "%0D"), (":", "%3A"), (",", "%2C")):
                        location = location.replace(char, encoded)
                    prefix = f"::warning file={location},line={number}::"
                else:
                    prefix = f"{location}:{number} "
                print(f"{prefix}Check {', '.join(hits)} against {cycle.as_posix()}")
    print(f"{cycle.as_posix()} - {len(sources)} candidates, {count} matching lines.")


def main():
    parser = argparse.ArgumentParser(description="Find references to identifiers mentioned in release notes.")
    parser.add_argument("cycles", nargs="*", type=Path)
    parser.add_argument("--base", help="Compare a pull request merge checkout against its base commit")
    parser.add_argument("--actions", action="store_true", help="Emit GitHub Actions warnings")
    args = parser.parse_args()
    if bool(args.cycles) == bool(args.base):
        parser.error("Supply either cycle paths or --base")
    cycles = changed_cycles(args.base) if args.base else args.cycles
    if not cycles:
        print("No cycle pages changed.")
    for cycle in cycles:
        check(cycle, args.actions)


if __name__ == "__main__":
    main()
