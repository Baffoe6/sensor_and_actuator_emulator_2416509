from __future__ import annotations

from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parent
    md_files = sorted(root.rglob("*.md"))

    changed = 0
    for path in md_files:
        original = path.read_text(encoding="utf-8", errors="surrogateescape")
        updated = original.replace("#", "").replace("*", "")

        if updated != original:
            path.write_text(updated, encoding="utf-8", errors="surrogateescape")
            changed += 1

    print(f"Processed {len(md_files)} markdown files; changed {changed}.")


if __name__ == "__main__":
    main()

