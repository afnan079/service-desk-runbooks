"""Fails if an article is missing a section or is not linked from the README."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent
SECTIONS = ["Symptoms", "Steps", "Confirm the fix", "Escalate when"]
readme = (ROOT / "README.md").read_text(encoding="utf-8")
articles = sorted((ROOT / "articles").glob("*.md"))
problems = []
for a in articles:
    found = re.findall(r"^## (.+)$", a.read_text(encoding="utf-8"), re.M)
    if found != SECTIONS:
        problems.append(f"{a.name}: sections are {found}, expected {SECTIONS}")
    if f"articles/{a.name}" not in readme:
        problems.append(f"{a.name}: not linked from README.md")
for link in re.findall(r"\((articles/[^)]+)\)", readme):
    if not (ROOT / link).exists():
        problems.append(f"README.md: broken link {link}")
print("\n".join(problems) or f"{len(articles)} articles OK")
sys.exit(bool(problems))
