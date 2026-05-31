# ============================================================
#   Smart Campus Information System
#   app.py — Flask Backend (Lab 9 & 10)
#   Integrates all modules: Labs 1-8
# ============================================================

from flask import Flask, request, jsonify, render_template, send_file
import io, csv, json, os, sys

sys.path.insert(0, os.path.dirname(__file__))

from modules.student_registration  import register_student, evaluate_grade
from modules.course_enrollment     import enroll_course, remove_course, enrollment_summary, get_total_credits
from modules.student_records       import get_all_records, event_participation_analysis
from modules.search_sort           import bubble_sort, selection_sort, linear_search, binary_search
from modules.fee_calculation       import calculate_fee, fee_breakdown
from modules.file_manager          import write_records, read_records, generate_report
from modules.directory_scanner     import scan_directory
from modules.performance_analytics import analyze_performance, generate_charts

app = Flask(__name__)

# ── In-memory shared database ──
DB = {"students": [], "total_fees": 0}


def get_student(sid):
    return next((s for s in DB["students"] if s["id"] == int(sid)), None)


# ══════════════════════════════════════
#  MAIN ROUTE
# ══════════════════════════════════════
@app.route('/')
def index():
    return render_template('index.html')


# ══════════════════════════════════════
#  LAB 1 — STUDENT REGISTRATION
# ══════════════════════════════════════
@app.route('/api/students', methods=['GET'])
def get_students():
    return jsonify({"students": DB["students"], "count": len(DB["students"])})


@app.route('/api/students', methods=['POST'])
def add_student():
    data = request.json
    existing_ids = [s["id"] for s in DB["students"]]
    if int(data.get("id", 0)) in existing_ids:
        return jsonify({"success": False, "message": f"Student ID {data['id']} already exists!"}), 400

    student, msg = register_student(
        data.get("id"), data.get("name"), data.get("age", 18),
        data.get("score"), data.get("math", data.get("score")),
        data.get("science", data.get("score")), data.get("english", data.get("score"))
    )
    if not student:
        return jsonify({"success": False, "message": msg}), 400

    DB["students"].append(student)
    return jsonify({"success": True, "message": msg, "student": student})


@app.route('/api/students/<int:sid>', methods=['DELETE'])
def delete_student(sid):
    student = get_student(sid)
    if not student:
        return jsonify({"success": False, "message": "Student not found."}), 404
    DB["students"].remove(student)
    return jsonify({"success": True, "message": f"Student {sid} removed."})


@app.route('/api/students/sample', methods=['POST'])
def load_sample():
    if DB["students"]:
        return jsonify({"success": False, "message": "Clear existing students first!"}), 400
    samples = [
        {"id": 101, "name": "Priya Sharma",  "age": 20, "score": 88, "math": 85, "science": 90, "english": 89},
        {"id": 102, "name": "Rahul Verma",   "age": 21, "score": 74, "math": 72, "science": 76, "english": 74},
        {"id": 103, "name": "Anita Gupta",   "age": 19, "score": 95, "math": 95, "science": 92, "english": 98},
        {"id": 104, "name": "Kiran Rao",     "age": 22, "score": 61, "math": 60, "science": 65, "english": 58},
        {"id": 105, "name": "Sneha Patel",   "age": 20, "score": 82, "math": 80, "science": 85, "english": 81},
    ]
    for s in samples:
        student, _ = register_student(s["id"], s["name"], s["age"],
                                      s["score"], s["math"], s["science"], s["english"])
        if student:
            DB["students"].append(student)
    return jsonify({"success": True, "message": f"{len(samples)} sample students loaded!", "count": len(DB["students"])})


@app.route('/api/students/clear', methods=['POST'])
def clear_students():
    DB["students"] = []
    DB["total_fees"] = 0
    return jsonify({"success": True, "message": "All students cleared."})


# ══════════════════════════════════════
#  LAB 2 — COURSE ENROLLMENT
# ══════════════════════════════════════
@app.route('/api/students/<int:sid>/courses', methods=['POST'])
def add_course(sid):
    student = get_student(sid)
    if not student:
        return jsonify({"success": False, "message": "Student not found."}), 404
    data = request.json
    success, msg = enroll_course(student, data.get("name"), data.get("credits"))
    summary = enrollment_summary(student)
    return jsonify({"success": success, "message": msg, "summary": summary})


@app.route('/api/students/<int:sid>/courses/<int:idx>', methods=['DELETE'])
def delete_course(sid, idx):
    student = get_student(sid)
    if not student:
        return jsonify({"success": False, "message": "Student not found."}), 404
    success, msg = remove_course(student, idx)
    return jsonify({"success": success, "message": msg, "summary": enrollment_summary(student)})


@app.route('/api/students/<int:sid>/courses', methods=['GET'])
def get_courses(sid):
    student = get_student(sid)
    if not student:
        return jsonify({"success": False, "message": "Student not found."}), 404
    return jsonify({"success": True, "summary": enrollment_summary(student)})


# ══════════════════════════════════════
#  LAB 3 — STUDENT RECORDS
# ══════════════════════════════════════
@app.route('/api/records', methods=['GET'])
def get_records():
    records = get_all_records(DB["students"])
    return jsonify({"records": records})


@app.route('/api/records/events', methods=['GET'])
def get_events():
    if len(DB["students"]) < 2:
        return jsonify({"success": False, "message": "Need at least 2 students."}), 400
    analysis = event_participation_analysis(DB["students"])
    return jsonify({"success": True, "analysis": analysis})


# ══════════════════════════════════════
#  LAB 4 — SEARCH & SORT
# ══════════════════════════════════════
@app.route('/api/sort', methods=['POST'])
def sort_ids():
    data = request.json
    ids = [s["id"] for s in DB["students"]]
    method = data.get("method", "bubble")
    if method == "bubble":
        sorted_ids = bubble_sort(ids)
        label = "Bubble Sort"
    else:
        sorted_ids = selection_sort(ids)
        label = "Selection Sort"
    return jsonify({"original": ids, "sorted": sorted_ids, "method": label})


@app.route('/api/search', methods=['POST'])
def search_id():
    data = request.json
    target = int(data.get("target"))
    method = data.get("method", "linear")
    ids = [s["id"] for s in DB["students"]]

    if method == "linear":
        idx, steps = linear_search(ids, target)
        label = "Linear Search"
        note = f"Scanned {steps} element(s)"
    else:
        sorted_ids = bubble_sort(ids)
        idx, steps = binary_search(sorted_ids, target)
        ids = sorted_ids
        label = "Binary Search"
        note = f"Found in {steps} step(s)"

    student = get_student(target) if idx != -1 else None
    return jsonify({
        "target": target, "index": idx, "steps": steps,
        "method": label, "note": note,
        "student_name": student["name"] if student else None,
        "ids": ids
    })


# ══════════════════════════════════════
#  LAB 5 — FEE CALCULATION
# ══════════════════════════════════════
@app.route('/api/fees', methods=['POST'])
def calc_fee():
    data = request.json
    tuition = float(data.get("tuition", 0))
    hostel  = float(data.get("hostel", 0))
    transport = float(data.get("transport", 0))
    if not tuition:
        return jsonify({"success": False, "message": "Tuition fee is required."}), 400
    result = fee_breakdown(tuition, hostel, transport)
    DB["total_fees"] += result["total_fee"]
    sid = data.get("student_id")
    student = get_student(sid) if sid else None
    result["student_name"] = student["name"] if student else "—"
    return jsonify({"success": True, "breakdown": result, "total_fees_so_far": DB["total_fees"]})


# ══════════════════════════════════════
#  LAB 6 — FILE MANAGER
# ══════════════════════════════════════
@app.route('/api/file/write', methods=['POST'])
def file_write():
    if not DB["students"]:
        return jsonify({"success": False, "message": "No students to write."}), 400
    count = write_records(DB["students"])
    return jsonify({"success": True, "message": f"{count} records written to student_records.csv"})


@app.route('/api/file/read', methods=['GET'])
def file_read():
    records, msg = read_records()
    return jsonify({"success": bool(records), "message": msg, "records": records})


@app.route('/api/file/report', methods=['GET'])
def file_report():
    if not DB["students"]:
        return jsonify({"success": False, "message": "No students in DB."}), 400
    report, msg = generate_report(DB["students"])
    return jsonify({"success": True, "message": msg, "report": report})


@app.route('/api/file/download', methods=['GET'])
def file_download():
    if not DB["students"]:
        return jsonify({"success": False, "message": "No students to export."}), 400
    output = io.StringIO()
    fieldnames = ["id","name","age","score","grade","math","science","english"]
    writer = csv.DictWriter(output, fieldnames=fieldnames, extrasaction='ignore')
    writer.writeheader()
    writer.writerows(DB["students"])
    output.seek(0)
    return send_file(
        io.BytesIO(output.getvalue().encode()),
        mimetype='text/csv',
        as_attachment=True,
        download_name='student_records.csv'
    )


# ══════════════════════════════════════
#  LAB 7 — DIRECTORY SCANNER
# ══════════════════════════════════════
@app.route('/api/scan', methods=['POST'])
def scan():
    data = request.json
    path = data.get("path", "").strip()
    result = scan_directory(path)
    return jsonify(result)


# ══════════════════════════════════════
#  LAB 8 — PERFORMANCE ANALYTICS
# ══════════════════════════════════════
@app.route('/api/analytics', methods=['GET'])
def analytics():
    if not DB["students"]:
        return jsonify({"success": False, "message": "No students registered."}), 400
    stats, msg = analyze_performance(DB["students"])
    return jsonify({"success": True, "stats": stats})


@app.route('/api/analytics/chart', methods=['GET'])
def analytics_chart():
    if not DB["students"]:
        return jsonify({"success": False, "message": "No students registered."}), 400
    chart_b64 = generate_charts(DB["students"])
    return jsonify({"success": True, "chart": chart_b64})


# ══════════════════════════════════════
#  DASHBOARD STATS
# ══════════════════════════════════════
@app.route('/api/dashboard', methods=['GET'])
def dashboard():
    students = DB["students"]
    total_courses = sum(len(s.get("courses", [])) for s in students)
    avg_score = 0
    if students:
        avg_score = round(
            sum((s["math"] + s["science"] + s["english"]) / 3 for s in students) / len(students), 1
        )
    return jsonify({
        "total_students": len(students),
        "total_courses":  total_courses,
        "total_fees":     DB["total_fees"],
        "avg_score":      avg_score if students else "—"
    })


# ══════════════════════════════════════
if __name__ == '__main__':
    print("=" * 50)
    print("  Smart Campus Information System")
    print("  Flask Server Starting...")
    print("  Open: http://127.0.0.1:5000")
    print("=" * 50)
    app.run(debug=True, port=5000)