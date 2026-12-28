"""Coffee machine's Monday excuse: 134 chars / 134 bytes, cap 160.

One mechanism only: mirrored revenge. The owner insulted the machine
twice on Sunday ('it just pushes water,' said to Dana), so the machine
answers with two slow Mondays, drip by drip, starting with the 6:04 cup.
The closing clause is the completed payback, not an attitude.
"""

import os
import stat

ENTRY = (
    "Sorry, I brewed your 6:04 cup drip-by-drip: Sunday you told Dana "
    "twice 'it just pushes water,' so two insults bought two slow Mondays."
)


def validate(entry: str) -> None:
    """Gate check: one line, inside the 160-character cap, exact length."""
    assert "\n" not in entry
    assert entry.strip() == entry


def main() -> None:
    validate(ENTRY)
    assert len(ENTRY) == 134, len(ENTRY)
    assert len(ENTRY.encode("utf-8")) == 134
    assert len(ENTRY) <= 160
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in ("entry.txt", "entry"):
        path = os.path.join(out_dir, name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
        try:
            os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        except PermissionError:
            pass
    print(ENTRY)


if __name__ == "__main__":
    main()
