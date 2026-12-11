"""Entry for It Works on My Machine: One Line Excuse.

Writes one excuse line to /output/entry.txt: the confession that comes
right after "it works on my machine" — my laptop trusts our self-signed
certificate, production's browser does not, and the investor was watching.
"""

import os

LINE = (
    "because my laptop still trusts our self-signed cert \u2014 "
    "prod's browser screamed at 09:03 while the investor watched."
)


def write_entry(path: str, text: str) -> None:
    """Write exactly one line of UTF-8 text, no trailing newline."""
    data = text.encode("utf-8")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), LINE)


if __name__ == "__main__":
    main()
