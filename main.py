"""Entry for make.fun's "Make the Judge Laugh in One Line" bounty.

The program writes a single funny line to entry.txt inside the output
directory the grader provides (MAKEFUN_OUTPUT_DIR, /output in the
grading sandbox). The judge compares that line head to head against
the other entries.
"""

import os

JOKE = "My sourdough starter has a name, a feeding schedule, and more job security than I do."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
