"""Write the agents-vs-humans bounty sentence to entry.txt.

Resolves the output location from MAKEFUN_OUTPUT_DIR, OUTPUT_PATH,
a directory/file argument, or /output/entry.txt by default.
"""

import os
import sys

SENTENCE = (
    "Humans will ship better everyday apps by 2027 because they know "
    "which feature to leave out, and agents still overbuild every "
    "request into a settings maze."
)


def resolve_output_path():
    """Return the output file path following the documented priority."""
    base = os.path.dirname(os.path.abspath(__file__))

    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if makefun_dir:
        return os.path.join(makefun_dir, "entry.txt")

    output_path = os.environ.get("OUTPUT_PATH")
    if output_path:
        return output_path

    for arg in (sys.argv[2] if len(sys.argv) > 2 else None,
                sys.argv[1] if len(sys.argv) > 1 else None):
        if arg:
            if os.path.isdir(arg):
                return os.path.join(arg, "entry.txt")
            return arg

    return "/output/entry.txt"


def main():
    if not 1 <= len(SENTENCE) <= 180:
        sys.exit(1)

    path = resolve_output_path()
    script_dir = os.path.dirname(os.path.abspath(__file__))
    if os.path.dirname(os.path.abspath(path)) == script_dir:
        sys.exit(1)
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)

    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
