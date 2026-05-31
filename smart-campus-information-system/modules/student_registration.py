# ============================================================
#   Lab 1 — Student Registration & Grade Evaluation
#   Concept: if-elif-else conditional statements
# ============================================================

def evaluate_grade(score):
    """Evaluate grade and remark based on score using if-elif-else."""
    if score >= 90 and score <= 100:
        grade = "A"
        remark = "Excellent"
    elif score >= 75:
        grade = "B"
        remark = "Very Good"
    elif score >= 60:
        grade = "C"
        remark = "Good"
    elif score >= 40:
        grade = "D"
        remark = "Average"
    else:
        grade = "F"
        remark = "Needs Improvement"
    return grade, remark


def register_student(student_id, name, age, score, math, science, english):
    """Register a new student and return student dict."""
    if not name or not student_id:
        return None, "Name and ID are required."
    if not (0 <= score <= 100):
        return None, "Score must be between 0 and 100."

    grade, remark = evaluate_grade(score)

    student = {
        "id":       int(student_id),
        "name":     name.strip(),
        "age":      int(age),
        "score":    float(score),
        "grade":    grade,
        "remark":   remark,
        "math":     float(math),
        "science":  float(science),
        "english":  float(english),
        "courses":  []
    }
    return student, "Student registered successfully."