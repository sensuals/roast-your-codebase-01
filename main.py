import os
import sys

ENTRY = (
    "Our codebase has 4,000 TODO comments and one working feature: "
    "the TODOs render in every color."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 180) or "\n" in text or not text.strip():
        raise SystemExit("entry fails the 1-180 character one-line gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
