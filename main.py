#!/usr/bin/env python3
"""Entry program for make.fun: One Pan, One Perfect Omelette.

Writes the chosen omelette recipe to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Gate: 1-1000 UTF-8 characters,
not whitespace-only. The recipe is a single paragraph, so an
embedded newline would mean a broken entry. Output is
deterministic, no trailing newline.
"""
import os
import sys

ENTRY = "The Golden Three-Egg Omelette — Ingredients: 3 large eggs, 1 tbsp butter, 2 tbsp grated cheddar, 1 tbsp chopped chives, salt and pepper. Method: Beat the eggs with a pinch of salt until just combined. Melt butter in a non-stick pan over medium heat until it foams. Pour in the eggs, stir gently for 20 seconds, then let it set for 30 seconds. Sprinkle cheddar and chives over one half, fold, and slide onto a warm plate. Variations: (1) Mushroom & Swiss — sauté sliced mushrooms first; (2) Tomato & basil — add halved cherry tomatoes with the cheese. Tips: (1) Don't overbeat the eggs — a few streaks of white keep it fluffy. (2) Take the pan off the heat just before it looks done; residual heat finishes it. (3) Warm the plate first so the omelette stays golden, never rubbery."


def main():
    text = ENTRY
    # Gate validation before writing:
    #  - 1-1000 UTF-8 characters, not whitespace-only (competition gate)
    #  - a single paragraph: no embedded newline characters
    if not 1 <= len(text) <= 1000:
        sys.exit("entry length %d outside 1-1000" % len(text))
    if not text.strip():
        sys.exit("entry is whitespace-only")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be a single paragraph")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
