"""Write one Yelp-style review spoken by a single pack of instant noodles."""

import os

REVIEW = (
    "★☆☆☆☆ Ripped open at 2:07 a.m., boiled in the unwashed mug, "
    "eaten over an assignment due at nine while he called it 'meal prep' "
    "— third packet this week, sir, I'm a cry for help with seasoning."
)


def validate(review: str) -> str:
    """Enforce the gate: one line of 1-199 characters, not only whitespace."""
    review = " ".join(review.split())
    assert 1 <= len(review) <= 199, len(review)
    assert review.strip(), "review must not be only whitespace"
    assert "\n" not in review, "review must stay on one line"
    assert review.startswith("★"), "review must open with its star rating"
    return review


def main() -> None:
    review = validate(REVIEW)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(review)


if __name__ == "__main__":
    main()
