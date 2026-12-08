"""One-sentence office joke (make.fun program/v1 entry)."""

import os

LINE = "My boss praised my work-life balance in a 9 PM email that ended with 'no rush, just need it by morning.'"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(out_path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
