# SPDX-License-Identifier: MIT
"""Write the one-line status entry for 'Quick Fix, Three Days Later'."""

from pathlib import Path

ENTRY = (
    "✅ The five-minute fix shipped on Day 3: changing 'Save' to "
    "'Save changes' somehow required a new database and resetting "
    "everyone's password. Please create a new account to enjoy the "
    "extra word."
)


def write_entry(target: Path) -> None:
    """Write ENTRY atomically, then verify the bytes on disk round-trip."""
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_suffix(".tmp")
    tmp.write_bytes(ENTRY.encode("utf-8"))
    tmp.replace(target)
    assert target.read_bytes().decode("utf-8") == ENTRY


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY, "one non-blank line only"
    try:
        write_entry(Path("/output/entry.txt"))
    except OSError:
        write_entry(Path("entry.txt"))


if __name__ == "__main__":
    main()
