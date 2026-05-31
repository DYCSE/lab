# ============================================================
#   Lab 3 — Student Record Data Management
#   Concept: Lists, Dictionaries, Sets
# ============================================================

def get_all_records(students):
    """Return list of student dicts with computed average."""
    records = []
    for student in students:
        avg = round((student["math"] + student["science"] + student["english"]) / 3, 2)
        records.append({**student, "average": avg})
    return records


def event_participation_analysis(students):
    """
    Use sets to analyze student participation in campus events.
    Event A = first half+1, Event B = second half with overlap.
    """
    names = [s["name"] for s in students]
    mid = len(names) // 2 + 1

    event_A = set(names[:mid])
    event_B = set(names[mid - 1:])

    # Set operations
    common       = event_A & event_B          # intersection
    all_students = event_A | event_B          # union
    only_A       = event_A - event_B          # difference A
    only_B       = event_B - event_A          # difference B

    return {
        "event_A":     sorted(event_A),
        "event_B":     sorted(event_B),
        "intersection": sorted(common),
        "union":        sorted(all_students),
        "only_A":       sorted(only_A),
        "only_B":       sorted(only_B),
    }