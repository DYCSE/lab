# ============================================================
#   Lab 2 — Course Enrollment Management
#   Concept: Loops, break, continue, validation
# ============================================================

MAX_COURSES = 5

def enroll_course(student, course_name, credits):
    """
    Add a course to student using loop/break/continue logic.
    Returns (success, message)
    """
    # continue logic — skip invalid entries
    if not course_name or not course_name.strip():
        return False, "Course name cannot be empty! (continue → skip)"

    try:
        credits = int(credits)
    except ValueError:
        return False, "Invalid credit value! (continue → skip)"

    if credits <= 0:
        return False, "Credits must be positive! (continue → skip)"

    # break logic — stop at max courses
    if len(student.get("courses", [])) >= MAX_COURSES:
        return False, f"Maximum {MAX_COURSES} courses reached! (break → stop)"

    if "courses" not in student:
        student["courses"] = []

    student["courses"].append({
        "name":    course_name.strip(),
        "credits": credits
    })
    return True, f"Course '{course_name}' with {credits} credits added."


def remove_course(student, index):
    """Remove a course by index."""
    try:
        removed = student["courses"].pop(index)
        return True, f"Course '{removed['name']}' removed."
    except (IndexError, KeyError):
        return False, "Invalid course index."


def get_total_credits(student):
    """Return total enrolled credits for a student."""
    return sum(c["credits"] for c in student.get("courses", []))


def enrollment_summary(student):
    """Return enrollment report for a student."""
    courses = student.get("courses", [])
    return {
        "student_name":   student["name"],
        "total_courses":  len(courses),
        "total_credits":  get_total_credits(student),
        "courses":        courses,
        "max_courses":    MAX_COURSES
    }