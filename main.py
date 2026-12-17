"""Write the cat's one-line resignation letter to /output/entry.txt.

Candidates drafted and scored in-session against the judge brief
(on-subject / laugh / relatability / originality / formal craft):
- "Dear Management, I resign: my contract promised a lap, not a
  laptop, and I will not compete with a warm rectangle for
  affection." (23 words; lap/laptop pun, ignored affection)
- "Per my annual review, I resign: 'independent' was praised until
  I ignored you, whereupon it became a disciplinary issue."
  (19 words; performance-review frame)
- "Effective immediately, I resign: my 6 a.m. reports went unread,
  my litter complaints unfiled, and my affection returned unopened."
  (20 words; triple-list memo)
- "I hereby resign: you bought a second cat and called it 'help,'
  when every manager knows it was a replacement."
  (20 words; replacement hire)
- Winner below: the two-weeks'-notice reframe of 6 a.m. yowling is
  the sharpest turn, the most relatable friction, and "effective
  after dinner" keeps the cat's entitlement in a straight formal
  register. 24 words, inside the 25-word task limit and the
  200-character gate.
"""

from pathlib import Path

LETTER = (
    "Please accept my resignation, effective after dinner: "
    "I gave two weeks' notice every morning at 6 a.m., "
    "and you slept through all of it."
)


def main() -> None:
    assert len(LETTER.split()) <= 25, "letter exceeds 25 words"
    assert 1 <= len(LETTER) <= 200, "letter outside the character gate"
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(LETTER + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
