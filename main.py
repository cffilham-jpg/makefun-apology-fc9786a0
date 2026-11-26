import os
from pathlib import Path


def main():
    # Create the destination before writing the one-line entry.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(
        "Sorry, I sent your vent draft to the group chat.\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
