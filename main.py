"""One-sentence office joke (make.fun program/v1 entry)."""

import os

LINE = "The intern asked what we do here, and three managers gave three different answers, all of them in a meeting about alignment."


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
