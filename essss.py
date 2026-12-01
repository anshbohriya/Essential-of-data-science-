"""Grade Garden: a simple student grade analyzer."""

import math
from collections import defaultdict

CUTOFFS = ((90, "A"), (80, "B"), (70, "C"), (60, "D"))


def grade(percent):
    return next((letter for cutoff, letter in CUTOFFS if percent >= cutoff), "F")


def bar(percent):
    filled = round(max(0, min(100, percent)) / 5)
    return f"[{'#' * filled}{'-' * (20 - filled)}]"


def number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if math.isfinite(value):
                return value
        except ValueError:
            pass
        print("  Enter a valid number.")


def read_scores():
    student = input("Student name: ").strip() or "Student"
    scores = []
    print("Add scores; leave subject blank to finish.")
    while subject := input("\nSubject: ").strip():
        title = input("  Assessment: ").strip() or "Assessment"
        while True:
            earned = number("  Points earned: ")
            possible = number("  Points possible: ")
            if possible > 0 and 0 <= earned <= possible:
                break
            print("  Earned points must be 0..possible; possible must be positive.")
        scores.append((subject, title, earned, possible))
    return student, scores


def report(student, scores):
    print(f"\n{'=' * 48}\n GRADE GARDEN | {student}\n{'=' * 48}")
    if not scores:
        print("No scores yet. Add an assessment whenever you're ready.")
        return

    groups = defaultdict(list)
    for subject, _, earned, possible in scores:
        groups[subject.casefold()].append((subject, earned, possible))

    def result(items):
        earned = sum(item[1] for item in items)
        possible = sum(item[2] for item in items)
        percent = earned / possible * 100
        return earned, possible, percent

    overall = result([(None, row[2], row[3]) for row in scores])
    print(f"\nOverall: {overall[2]:.1f}% ({grade(overall[2])}) {bar(overall[2])}")
    print(f"Points: {overall[0]:g}/{overall[1]:g} across {len(scores)} assessments")
    subjects = [(items[0][0], result(items)) for items in groups.values()]
    subjects.sort(key=lambda item: item[1][2], reverse=True)
    print("\nSUBJECT GARDEN")
    for name, (_, _, percent) in subjects:
        print(f"  {name}: {percent:.1f}% ({grade(percent)}) {bar(percent)}")

    best, focus = subjects[0], subjects[-1]
    wins = sum(earned / possible >= 0.9 for _, _, earned, possible in scores)
    next_cutoff = next((cutoff for cutoff, _ in reversed(CUTOFFS)
                        if focus[1][2] < cutoff), None)
    milestone = (f"{next_cutoff - focus[1][2]:.1f} points to "
                 f"{grade(next_cutoff)}" if next_cutoff else "A range reached")
    print("\nGROWTH NOTES")
    print(f"  Bright spot: {best[0]}; focus next on {focus[0]}.")
    print(f"  A-level assessments: {wins}. Next milestone: {milestone}.")
    print("Keep tending the garden - progress grows from practice.")


def main():
    try:
        report(*read_scores())
    except (EOFError, KeyboardInterrupt):
        print("\nInput ended; report not created.")


if __name__ == "__main__":
    main()
