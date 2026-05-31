# ============================================================
#   Lab 6 — File Handling for Student Academic Records
#   Concept: File I/O, CSV read/write, report generation
# ============================================================

import csv
import os

FILE_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'student_records.csv')
FIELDNAMES = ["id", "name", "age", "score", "grade", "math", "science", "english"]


def write_records(students):
    """Write student records to CSV file."""
    os.makedirs(os.path.dirname(FILE_PATH), exist_ok=True)
    with open(FILE_PATH, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(students)
    return len(students)


def read_records():
    """Read student records from CSV file."""
    if not os.path.exists(FILE_PATH):
        return [], "File not found. Write records first."
    records = []
    with open(FILE_PATH, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            records.append(row)
    return records, f"Read {len(records)} records successfully."


def generate_report(students):
    """Generate a statistical report from student records."""
    if not students:
        return None, "No records found."

    total = len(students)
    scores = [(float(s["math"]) + float(s["science"]) + float(s["english"])) / 3
              for s in students]
    avg = round(sum(scores) / total, 2)
    top_idx = scores.index(max(scores))

    report = {
        "total_students": total,
        "average_score":  avg,
        "highest_score":  round(max(scores), 2),
        "lowest_score":   round(min(scores), 2),
        "top_student":    students[top_idx]["name"],
        "top_score":      round(max(scores), 2),
    }
    return report, "Report generated successfully."