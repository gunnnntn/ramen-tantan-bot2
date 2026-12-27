#!/usr/bin/env python3
"""Write one tantanmen-style ramen recipe line to entry.txt (stdlib only).

Candidate notes (brainstorm 12, first 3 discarded as cliches):
  discarded: 12-hour tonkotsu (not cookable tonight), instant noodles with
  egg and cheese (no built broth), classic Sapporo miso-corn-butter.
  also passed: black garlic oil and miso-tahini (saturated in the field),
  Kewpie mayo emulsion (strong trick, thinner bowl), soy-milk tantanmen
  (authentic, less surprising), yaki-miso, tomato-miso, Parmesan rind,
  coconut curry, kimchi-cheese.
  chosen: peanut-butter tantanmen - complete bowl (broth, tare, noodles,
  protein/vegetable/crunch toppings) with one pantry trick up front.
"""
import os

LINE = (
    "Whisk 1 tbsp peanut butter, 1 tbsp soy, 1 tsp black vinegar and "
    "chili crisp into 500ml hot stock simmered with ginger, add 90g "
    "noodles boiled 2 min, top with garlic pork mince, bok choy and "
    "peanuts."
)


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        try:
            os.makedirs(out_dir, exist_ok=True)
        except OSError:
            out_dir = os.getcwd()
    return os.path.join(out_dir, "entry.txt")


def main():
    # Gate guard: one sentence, 1-200 UTF-8 characters, no second line.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    assert LINE.endswith(".") and LINE.count(".") == 1
    with open(output_path(), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
