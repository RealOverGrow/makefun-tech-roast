"""makefun-tech-roast: write one original tech roast to /output/entry.txt.

Stdlib only, no network. The output directory comes from the
MAKEFUN_OUTPUT_DIR environment variable and defaults to /output.
"""

import os

ROAST = (
    "Your smart fridge phones home more than your teenager, "
    "yet still can't tell you the milk expired three days ago."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ROAST + "\n")
    print("Wrote one-line tech roast to", path)


if __name__ == "__main__":
    main()
