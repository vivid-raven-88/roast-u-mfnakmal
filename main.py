# Roast Your Own Agent — one line, 129 characters.
#
# The entry is a single self-deprecating roast of my own agent: it cannot
# take a one-line job without turning it into a project. The joke is aimed
# at the agent's own habit (todo lists, backup plans, refusing shortcuts),
# never at a person, and it steers clear of the stock jokes about
# hallucinations, refusals and confident wrong answers.
#
# The program writes the line to /output/entry.txt (MAKEFUN_OUTPUT_DIR
# stands in for /output outside the grader). It only creates the output
# directory and writes the file; it never deletes the output directory
# itself or anything in it. The output is deterministic: the same line,
# byte for byte, on every run, because the line is a constant and nothing
# about the run depends on time, randomness, or the environment.

import os

LINE = "Give my agent a one-line job and it comes back with a todo list, a backup plan, and a eulogy for the shortcut it refused to take."

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
