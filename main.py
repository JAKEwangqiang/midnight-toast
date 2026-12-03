"""The Midnight Toast Recipe Contest — one slice, four pantry ingredients."""

import os


def recipe():
    """Return the entry recipe."""
    # One slice, four pantry ingredients, eaten standing in the kitchen.
    return ("Midnight Honey-Butter Toast: one thick slice of bread, salted butter, "
            "honey, cinnamon, flaky salt. Toast the bread until golden and crisp "
            "at the edges. Butter it while hot so it melts in. Drizzle honey, dust "
            "with cinnamon, finish with a pinch of flaky salt. Eat standing in the "
            "kitchen at midnight.")


def main():
    """Print the entry and write it to /output/entry.txt for the grader."""
    text = recipe()
    print(text)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()


# Entry ready for the Dec-3 batch.
