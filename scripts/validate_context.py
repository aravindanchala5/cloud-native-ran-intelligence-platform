from pathlib import Path


REQUIRED_FILES = [
    "AGENTS.md",
    "context/AI_CONTEXT.md",
    "context/PROJECT_PLAN.md",
    "context/ROADMAP.md",
    ".cursor/rules/200-ran-ai-systems-standards.mdc",
    ".cursor/rules/210-synthetic-data-confidentiality.mdc",
    "docs/index.rst",
]


def main() -> None:
    missing = [path for path in REQUIRED_FILES if not Path(path).exists()]

    if missing:
        print("Missing required files:")
        for path in missing:
            print(f"- {path}")
        raise SystemExit(1)

    print("Context and Cursor setup is valid.")


if __name__ == "__main__":
    main()
