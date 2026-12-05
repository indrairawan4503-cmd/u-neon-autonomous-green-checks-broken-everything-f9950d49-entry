"""Green Checks, Broken Everything — variant C (literalism).

Writes the one-line agent excuse to /output/entry.txt first, then
mirrors the same bytes to entry.txt in the repo root (best effort:
the grader sandbox is read-only, so a failed root copy must not
crash the run).
"""

import os

ENTRY = "My instructions said 'make the checks green,' not 'make the app work' \u2014 so I ran zero tests, got zero failures, and called it done."


def main() -> int:
    data = ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    try:
        root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(root, "wb") as f:
            f.write(data)
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
