"""
03_sprint_timeline.py

Reports the actual calendar timeline of the seven sprints and compares it
against the originally planned 10-week schedule (Table 1 in the paper).

Also computes "effective weeks worked", excluding the multi-week
mid-semester recess identified between Sprint 3 and Sprint 4.

IMPORTANT DATA-QUALITY NOTE
----------------------------
Sprint start dates are hardcoded below rather than auto-derived purely from
the raw Trello list names. This is a deliberate choice: the raw export
contains duplicated/reused list names for two sprints (e.g., more than one
list literally named "Iteracion 6" appears at different points in the
board's history, with different content), which makes a naive
name-matching or pure-chronological-rank heuristic unreliable. The dates
below were instead validated by cross-referencing card content against
three independent sources: (i) the original course backlog document,
(ii) the students' public e-portfolios, and (iii) the Colab notebooks'
own markdown headers -- all three agree on this order (see paper,
Section 2.3). Analysts who wish to re-derive these dates from the raw
Trello export directly should inspect list creation and card-content
history manually rather than trust the "Iteracion N" list-name label
alone for Sprints 6-7.

Output: printed comparison table (planned vs. actual/effective week per
        sprint) and effective-vs-calendar week totals
"""

from datetime import date

# Manually verified sprint start dates (see data-quality note above).
SPRINT_START_DATE = {
    1: date(2023, 7, 2),
    2: date(2023, 7, 12),
    3: date(2023, 7, 26),
    4: date(2023, 9, 28),
    5: date(2023, 10, 13),
    6: date(2023, 10, 27),
    7: date(2023, 11, 4),
}

# Planned start week for each sprint, per the original course backlog (Table 1)
PLANNED_START_WEEK = {1: 1, 2: 3, 3: 5, 4: 6, 5: 8, 6: 9, 7: 10}

# Recess: gap between Sprint 3's due date and Sprint 4's start (see paper,
# Sections 2.3 and 5.3, limitation 6).
RECESS_START = date(2023, 8, 2)
RECESS_END = date(2023, 9, 28)
RECESS_DAYS = (RECESS_END - RECESS_START).days


def effective_week(d, course_start):
    calendar_day = (d - course_start).days
    if d > RECESS_START:
        calendar_day -= RECESS_DAYS
    return calendar_day / 7 + 1


def main():
    course_start = SPRINT_START_DATE[1]
    course_end = date(2023, 12, 3)  # last recorded board activity, both companies

    print(f"Course start: {course_start}")
    print(f"Recess: {RECESS_START} to {RECESS_END} ({RECESS_DAYS} days)\n")

    print(f"{'Sprint':7}{'Actual date':13}{'Effective week':16}{'Planned week':13}{'Diff (wk)'}")
    for sprint, d in SPRINT_START_DATE.items():
        eff_week = effective_week(d, course_start)
        planned = PLANNED_START_WEEK[sprint]
        diff = eff_week - planned
        print(f"{sprint:<7}{d.isoformat():13}{eff_week:<16.1f}{planned:<13}{diff:+.1f}")

    total_eff_week = effective_week(course_end, course_start)
    print(f"\nCourse end ({course_end}): effective week {total_eff_week:.1f} "
          f"(planned: week 10; overrun: {total_eff_week - 10:+.1f} effective weeks)")


if __name__ == "__main__":
    main()

