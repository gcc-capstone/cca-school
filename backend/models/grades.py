"""Grade levels, stored as integers so they sort and compare correctly.

Kindergarten is 0, 1st grade is 1, ... 12th grade is 12. Use GRADE_LABELS
to turn a stored grade into display text.
"""

MIN_GRADE = 0
MAX_GRADE = 12

GRADE_LABELS: dict[int, str] = {
    0: "K", 1: "1st", 2: "2nd", 3: "3rd",
    **{g: f"{g}th" for g in range(4, MAX_GRADE + 1)},
}
