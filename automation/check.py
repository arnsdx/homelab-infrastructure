"""Offline checks for the published snapshot. Run with Python 3.9+."""
from pathlib import Path
import ipaddress
import re
import sys
import posixpath

ROOT = Path(__file__).resolve().parents[1]
errors = []
files = {p.relative_to(ROOT).as_posix(): p for p in ROOT.rglob("*")
         if p.is_file() and ".git" not in p.relative_to(ROOT).parts}
docs = {n: p.read_text(encoding="utf-8") for n, p in files.items() if n.endswith(".md")}
extra = {".gitignore", ".gitattributes", "automation/check.py"}
rules = {
    "unique ID": r"(?i)\b[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}\b",
    "hardware address": r"(?i)\b(?:[0-9a-f]{2}[:-]){5}[0-9a-f]{2}\b",
    "email": r"[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}",
    "local name": r"(?i)\b[\w.-]+\.(?:lan|corp|home|internal|local)\b",
    "home path": r"(?i)(?:[a-z]:[\\/]users[\\/]|/home/|/Users/)",
    "secret assignment": r"(?i)\b(?:password|token|secret|api[_-]?key)\s*[:=]\s*\S+",
    "key or authorization": r"(?i)BEGIN (?:\w+ )?PRIVATE KEY|Bearer\s+[a-z0-9._-]{12,}|ssh-\w+ AAAA",
    "opaque value": r"(?<![\w-])(?:[A-Za-z0-9+_=-]{46,}|(?=[A-Za-z0-9+/=_-]*[A-Z0-9])[A-Za-z0-9+/=_-]{46,})(?![\w-])",
}
links = 0


def check(ok, description):
    if not ok:
        errors.append(description)


check(docs["README.md"] == docs["README.ru.md"], "Russian overview mismatch")
for path, body in docs.items():
    if path != "README.en.md":
        check(re.search(r"[А-Яа-яЁё]",body), "Russian text missing in "+path)

for name in files:
    check(name in docs or name in extra, f"Unexpected file {name}")
for name, text in docs.items():
    check(text.startswith("# "), f"Missing title in {name}")
    check(text.count("```") % 2 == 0, f"Unclosed fence in {name}")
    for link in re.findall(r"\]\(([^)]+)\)", text):
        if link.startswith("https://"):
            continue
        links += 1
        target = posixpath.normpath(posixpath.join(posixpath.dirname(name), link))
        check(target in files, f"Missing or case-mismatched target in {name}")
    for number, line in enumerate(text.splitlines(), 1):
        for label, pattern in rules.items():
            check(not re.search(pattern, line), f"{name} line {number} possible {label}")
        for candidate in re.findall(r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.])", line):
            try:
                ipaddress.IPv4Address(candidate)
            except ValueError:
                continue
            errors.append(f"{name} line {number} review IPv4 literal")

diagrams = [n for n in docs if re.match(r"diagrams/\d\d-", n)]
check(len(diagrams) == 9, "Diagram count")
for name in diagrams:
    check(docs[name].count("```mermaid\nflowchart ") == 1, f"Diagram fence in {name}")
cases = [n for n in docs if re.match(r"incidents/\d\d-", n)]
check(len(cases) == 5, "Case count")
for name in cases:
    check(docs[name].count("\n## ") == 10, f"Case structure in {name}")

inventory = docs["inventory/README.md"]
hosts = [[int(v.strip()) for v in line.strip("|").split("|")[1:]]
         for line in inventory.splitlines() if re.match(r"^\| HV-[AB] \| \d+ ", line)]
check(len(hosts) == 2, "Host count")
check([sum(c) for c in zip(*hosts)] == [14, 8, 3, 74, 96], "Guest and resource totals")
groups = inventory.split("| Группа ВМ |")[1]
check(sum(int(v) for v in re.findall(r"^\| [^|]+ \| (\d+) \|", groups, re.M)) == 14,
      "Workload groups")
print(f"{len(docs)} Markdown files, {links} internal links, {len(diagrams)} diagrams, "
      f"{len(cases)} cases, {len(errors)} issues")
for error in errors:
    print(error)
sys.exit(bool(errors))
