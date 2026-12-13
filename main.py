"""Write one funny AI-coworker line to entry.txt (94 chars, gate 1-120)."""

import os

LINE = (
    "My AI coworker never sleeps, never eats, and still asks "
    "for a raise every time I say 'please'."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
