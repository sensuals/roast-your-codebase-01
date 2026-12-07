import os
import sys

ENTRY = (
    "Admin checks role == 'admin ' from a 2020 CSV import, so real admins are "
    "locked out while Dimas, imported with the space, approved March's $9,400 "
    "payroll and his own $600 bonus."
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
