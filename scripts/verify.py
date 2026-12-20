"""Check the repository foundation without third-party packages."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = """
AGENTS.md
CLAUDE.md
CONTRIBUTING.md
SECURITY.md
docs/product.md
docs/architecture.md
docs/constraints.md
docs/development.md
docs/agent-workflow.md
docs/definition-of-done.md
docs/testing.md
docs/decisions/README.md
.github/CODEOWNERS
.github/pull_request_template.md
.editorconfig
.gitignore
.github/workflows/ci.yml
README.md
""".split()


def verify(root):
    for name in REQUIRED:
        path = root / name
        if not path.is_file() or not path.read_text(encoding="utf-8").strip():
            yield f"Missing or empty: {name}"
            continue
        if path.suffix != ".md":
            continue
        body = path.read_text(encoding="utf-8")
        if name == "CLAUDE.md" and "@AGENTS.md" not in body.splitlines():
            yield "CLAUDE.md must import @AGENTS.md"
        for link in re.findall(r"\]\(([^)\s]+)\)", body):
            if link.startswith(("#", "https:", "http:", "mailto:")):
                continue
            target = (path.parent / link.split("#")[0]).resolve()
            if not target.is_relative_to(root) or not target.exists():
                yield f"{name}: invalid local link {link}"


if __name__ == "__main__":
    errors = list(verify(ROOT))
    if errors:
        raise SystemExit("\n".join(errors))
    print("Harness checks passed.")
