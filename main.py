"""One-sentence excuse spoken by the bus that drove past your stop."""

import os

LINE = (
    "Sorry, I saw you waving with the grocery bag sawing into your "
    "wrist, but the woman in 3B had just yanked my cord twice and, "
    "at my mileage, I never argue with a lady who dings like she "
    "means it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line length {len(LINE)} outside 1-280"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
