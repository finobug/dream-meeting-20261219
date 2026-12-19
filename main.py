#!/usr/bin/env python3
"""Late-to-work excuse, dream-meeting attendance angle. Stdlib only; writes /output/entry.txt."""
import os

TEXT = 'I accepted the 9 a.m. invite in a dream, attended it there, and woke up waiting for the meeting notes.'


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
