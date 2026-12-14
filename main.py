#!/usr/bin/env python3
"""Reusable product-photo prompt formula + one filled example."""
import os
from pathlib import Path

ENTRY = (
    "FORMULA: Studio e-commerce photo of [PRODUCT] on [SURFACE], "
    "[BACKGROUND] seamless backdrop, [ANGLE] camera angle, [LENS] lens, "
    "[LIGHTING] lighting with soft shadow, [PROP] beside it for scale, "
    "sharp label, true colors, clean premium style, no hands, no text.\n"
    "EXAMPLE: Studio e-commerce photo of a 100 ml amber serum bottle on wet slate, "
    "warm beige seamless backdrop, 45-degree camera angle, 85mm lens, "
    "diffused window lighting with soft shadow, one eucalyptus sprig beside it "
    "for scale, sharp label, true colors, clean premium style, no hands, no text."
)


def main() -> None:
    text = ENTRY.strip()
    chars = len(text)
    words = len(text.split())
    if not 1 <= chars <= 780:
        raise ValueError(f"entry must be 1-780 chars, got {chars}")
    if words >= 120:
        raise ValueError(f"entry must be under 120 words, got {words}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    tmp = out_dir / "entry.txt.tmp"
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(target)
    print(f"wrote {target} chars={chars} words={words}")


if __name__ == "__main__":
    main()
