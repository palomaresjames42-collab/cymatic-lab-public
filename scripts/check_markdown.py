"""Validate local Markdown links and basic repository documentation integrity."""
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"!?(?:\[[^\]]*\])\(([^)\s]+)(?:\s+[^)]*)?\)")

def main() -> int:
    errors = []
    markdown = sorted(ROOT.rglob("*.md"))
    if not markdown:
        errors.append("No Markdown documentation files found.")
    readme = ROOT / "README.md"
    if not readme.is_file() or not readme.read_text(encoding="utf-8").lstrip().startswith("# "):
        errors.append("README.md must exist and begin with a level-one heading.")
    for document in markdown:
        source = document.read_text(encoding="utf-8")
        for target in LINK.findall(source):
            target = target.strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            path = unquote(parsed.path)
            candidate = (ROOT / path.lstrip("/")) if path.startswith("/") else (document.parent / path)
            if not candidate.exists():
                errors.append(f"{document.relative_to(ROOT)}: broken local link: {target}")
    if errors:
        print("Documentation checks failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Validated {len(markdown)} Markdown files and local links.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
