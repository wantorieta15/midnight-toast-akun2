#!/usr/bin/env python3
"""Midnight Toast Recipe Contest -- Akun 2 entry writer.

Builds one toast recipe from structured parts (title, method
steps, closing line) and writes it to /output/entry.txt:
one slice of brioche plus four pantry ingredients
(peanut butter, banana, honey, sea salt), with the
banana caramelised briefly in the same dry pan.
Standard library only.
"""

import os

TITLE = "Midnight Caramel-Banana Brioche"

# Each method step is one sentence of the finished paragraph.
METHOD_STEPS = [
    "Toast 1 thick slice of brioche in a dry pan, 1 minute a side, "
    "until golden and crisp at the edges.",
    "Spread on 1 tbsp creamy peanut butter, edge to edge.",
    "In the same hot pan, lay 6 thin banana slices in a single layer; "
    "cook 30 seconds a side until golden and syrupy at the edges.",
    "Pile the warm, caramelised bananas over the peanut butter, "
    "drizzle 1 tsp honey, and finish with a pinch of flaky sea salt.",
]

CLOSING = (
    "Sweet, salty, crunchy-soft \u2014 eat it warm, "
    "straight from the pan, at midnight."
)


class ToastRecipe:
    """Assembles the entry text from its structural parts."""

    def __init__(self, title, steps, closing):
        self.title = title
        self.steps = list(steps)
        self.closing = closing

    def body(self):
        sentences = self.steps + [self.closing]
        return " ".join(sentences)

    def render(self):
        return "{}\n\n{}".format(self.title, self.body())


def build_recipe():
    return ToastRecipe(TITLE, METHOD_STEPS, CLOSING)


def resolve_output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def write_entry(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


def main():
    recipe = build_recipe()
    text = recipe.render()
    write_entry(resolve_output_path(), text)


if __name__ == "__main__":
    main()
