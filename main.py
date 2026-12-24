#!/usr/bin/env python3
"""One-line classic fast-food cheeseburger recipe entry.

The program assembles a single, followable recipe line from concrete
ingredients and cooking steps, validates it against the entry rules,
and writes it to the expected output location.  It is deterministic:
the same line is produced on every run, using only the standard
library and no randomness, clock, network, or environment input.
"""

from dataclasses import dataclass
from pathlib import Path


MAX_CHARS = 160
MIN_CHARS = 1
REQUIRED_WORDS = ("bun", "patty", "cheese")
CLASSIC_WORDS = (
    "sesame",
    "beef",
    "american cheese",
    "pickles",
    "diced onion",
    "ketchup",
    "mustard",
)
FORBIDDEN_WORDS = (
    "lettuce",
    "tomato",
    "bacon",
    "avocado",
    "mayonnaise",
    "bbq",
    "jalapeno",
)


@dataclass(frozen=True)
class Ingredient:
    """One concrete component of the burger, with its amount."""

    amount: str
    name: str

    def render(self) -> str:
        return f"{self.amount} {self.name}".strip()


BUN = Ingredient("soft golden sesame", "bun")
PATTY = Ingredient("salted 45g thin beef", "patty")
CHEESE = Ingredient("American", "cheese")
TOPPINGS = (
    Ingredient("2", "pickles"),
    Ingredient("diced", "onion"),
    Ingredient("", "ketchup"),
    Ingredient("", "mustard"),
)


def cooking_steps() -> tuple[str, ...]:
    """Return the recipe steps in the order a cook performs them."""
    toppings = ", ".join(item.render() for item in TOPPINGS)
    return (
        f"Toast {BUN.render()}",
        f"sear {PATTY.render()} 90s/side, melt {CHEESE.render()} atop",
        f"add {toppings}",
        "serve hot",
    )


def assemble_line() -> str:
    """Join the ordered steps into exactly one appetising line."""
    return "; ".join(cooking_steps()) + "."


def validate_line(line: str) -> None:
    """Raise ValueError unless the line satisfies every entry rule."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    lowered = line.lower()
    for word in REQUIRED_WORDS:
        if word not in lowered:
            raise ValueError(f"missing required word: {word}")
    for word in CLASSIC_WORDS:
        if word not in lowered:
            raise ValueError(f"missing classic element: {word}")
    for word in FORBIDDEN_WORDS:
        if word in lowered:
            raise ValueError(f"off-brief ingredient present: {word}")
    if not line.endswith("."):
        raise ValueError("line should read as a complete recipe")


def output_path() -> Path:
    """Prefer the grader output directory when it already exists.

    The directory itself is never created, removed, or chmodded here;
    when it is absent (for example during a local check) the entry is
    written next to this script instead.
    """
    grader_dir = Path("/output")
    if grader_dir.is_dir():
        return grader_dir / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def write_entry(line: str) -> Path:
    """Write the validated line, falling back locally on any error."""
    target = output_path()
    try:
        target.write_text(line + "\n", encoding="utf-8")
    except OSError:
        target = Path(__file__).resolve().parent / "entry.txt"
        target.write_text(line + "\n", encoding="utf-8")
    return target


def main() -> None:
    line = assemble_line()
    validate_line(line)
    written = write_entry(line)
    print(line)
    print(f"chars={len(line)} path={written}")


if __name__ == "__main__":
    main()
