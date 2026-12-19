"""One-line late-to-work excuse entry.

Second writing pass: the line survived a blind duel because the cause
is physical and instantly pictured -- a piano blocks the stairs, so
the delay needs no explaining -- while the final clause promotes the
speaker from bystander to crew. That promotion is the twist, so it
stays last and nothing follows it.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 two men moving a piano down my stairs "
    "recruited me as the third man at the landing."
)


def check_line(line):
    """Third pass guard: exactly one line, inside the length gate."""
    if "\n" in line or not line.strip():
        raise ValueError("entry must be a single non-empty line")
    if len(line) > 140:
        raise ValueError("entry exceeds 140 characters")
    return line


def write_entry(path="/output/entry.txt"):
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(check_line(EXCUSE))


if __name__ == "__main__":
    write_entry()
