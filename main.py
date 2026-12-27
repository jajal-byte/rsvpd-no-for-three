"""Your Alarm Clock Writes Your Excuse Note — RSVP'd No for All Three.

Writes the single line to /output/entry.txt, exactly as the bounty
grader expects. Nothing else is written anywhere.

The clock owns the blame in its own voice. Rule of three with the
third item turning: dentist, performance review, then his ex's
wedding. The second action is irreversible — the clock did not just
stay silent, it RSVP'd no for all three. No snooze-count, no thrown
clock, no mother — the saturated clusters are left alone.
"""

import os

LINE = (
    "Please excuse him: I let him sleep through the dentist, the "
    "performance review, and his ex's wedding. I RSVP'd no for all three."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, cap is 200"
    # Guard the joke's shape: if a future edit drops a beat, fail
    # loudly instead of shipping a flatter line.
    for beat in ("dentist", "ex's wedding", "RSVP'd no for all three"):
        assert beat in LINE, f"missing beat: {beat}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
