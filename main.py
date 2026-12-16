"""One calm sentence for the outage status page at 3 a.m.

The line is built from the four things a tired reader needs: the
hour, the honest state, one reassurance, and work already under
way. It is held to the 140-character gate before writing.
"""

import os

HOUR = "3 a.m. status"
STATE = "production is down"
REASSURANCE = "data is safe, coffee is on"
PROMISE = "we're fixing it before your alarm has to know"


def status_line() -> str:
    line = f"{HOUR}: {STATE}, {REASSURANCE}, and {PROMISE}."
    if len(line) > 140:
        raise ValueError(f"status line is {len(line)} characters, over 140")
    # Calm and honest, never scary: name the hour and the outage,
    # say what is safe, and keep panic words off the status page.
    for anchor in ("3 a.m.", "production is down", "data is safe"):
        if anchor not in line:
            raise ValueError(f"status line is missing: {anchor}")
    for panic in ("catastrophic", "disaster", "data loss", "unknown"):
        if panic in line.lower():
            raise ValueError(f"status line must not say: {panic}")
    if "\n" in line:
        raise ValueError("the status page gets one sentence")
    return line


def post(line: str) -> None:
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    draft = path + ".tmp"
    with open(draft, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    os.chmod(draft, 0o644)
    os.replace(draft, path)


if __name__ == "__main__":
    post(status_line())
