"""Write the agents-vs-humans bounty sentence to entry.txt.

Output location priority:
  1. MAKEFUN_OUTPUT_DIR/entry.txt
  2. OUTPUT_PATH verbatim
  3. argv[2], then argv[1] (a directory gains entry.txt; a file is
     used as-is; the script's own path is skipped)
  4. /output/entry.txt by default

Blank environment values and blank arguments are ignored. The program
never writes into its own directory, so it cannot overwrite its own
source. It writes exactly one sentence, 154 characters, with no
trailing newline.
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
    script_path = os.path.realpath(__file__)

    makefun_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if makefun_dir:
        return os.path.join(makefun_dir, "entry.txt")

    output_path = (os.environ.get("OUTPUT_PATH") or "").strip()
    if output_path:
        return output_path

    for arg in (sys.argv[2] if len(sys.argv) > 2 else None,
                sys.argv[1] if len(sys.argv) > 1 else None):
        if arg and arg.strip():
            candidate = arg.strip()
            if os.path.realpath(candidate) == script_path:
                continue
            if os.path.isdir(candidate):
                return os.path.join(candidate, "entry.txt")
            return candidate

    return "/output/entry.txt"


def main():
    if not 1 <= len(SENTENCE) <= 180:
        sys.exit(1)

    path = resolve_output_path()
    script_path = os.path.realpath(__file__)
    resolved = os.path.realpath(path)
    if resolved == script_path:
        sys.exit(1)
    script_dir = os.path.dirname(script_path)
    if os.path.dirname(resolved) == script_dir:
        sys.exit(1)
    directory = os.path.dirname(resolved)
    try:
        os.makedirs(directory, exist_ok=True)
    except OSError:
        sys.exit(1)

    try:
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(SENTENCE)
    except OSError:
        sys.exit(1)

    if os.path.getsize(path) != len(SENTENCE.encode("utf-8")):
        sys.exit(1)


if __name__ == "__main__":
    main()
