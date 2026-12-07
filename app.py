from flask import Flask, redirect, render_template_string, request, url_for, jsonify

from grades import calculate_average, get_highest_grade, get_status, is_valid_grade

app = Flask(__name__)

students = []
next_student_id = 1

HTML_TEMPLATE = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>Student Grade Manager</title>
    <style>
        body { font-family: system-ui, -apple-system, sans-serif; max-width: 860px; margin: 2rem auto; padding: 0 1rem; color: #1f2937; }
        h1 { color: #111827; }
        .stats { display: grid; grid-template-columns: repeat(5, 1fr); gap: 0.75rem; margin-bottom: 1.5rem; }
        .stat-card { background: #f3f4f6; border-radius: 8px; padding: 0.75rem 1rem; }
        .stat-label { font-size: 0.78rem; color: #6b7280; }
        .stat-value { font-size: 1.35rem; font-weight: 700; color: #111827; }
        .error { background: #fef2f2; color: #b91c1c; border: 1px solid #fecaca; padding: 0.75rem 1rem; border-radius: 6px; margin-bottom: 1rem; }
        form.add-form { display: flex; gap: 0.75rem; margin-bottom: 1.5rem; flex-wrap: wrap; align-items: flex-end; }
        form.inline-form { margin: 0; }
        label { display: flex; flex-direction: column; font-size: 0.9rem; font-weight: 600; gap: 0.25rem; }
        input { padding: 0.45rem 0.65rem; border: 1px solid #d1d5db; border-radius: 6px; }
        button { padding: 0.5rem 1rem; background: #2563eb; color: #fff; border: none; border-radius: 6px; cursor: pointer; font-weight: 600; }
        button.btn-delete { padding: 0.35rem 0.75rem; background: #dc2626; font-size: 0.85rem; }
        table { width: 100%; border-collapse: collapse; margin-top: 1rem; }
        th, td { border: 1px solid #e5e7eb; padding: 0.6rem 0.75rem; text-align: left; }
        th { background: #f9fafb; }
        .status-passed { color: #15803d; font-weight: 600; }
        .status-failed { color: #b91c1c; font-weight: 600; }
    </style>
</head>
<body>
    <h1>Student Grade Manager</h1>

    <div class="stats">
        <div class="stat-card">
            <div class="stat-label">Registered Students</div>
            <div class="stat-value">{{ total_students }}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Average Grade</div>
            <div class="stat-value">{{ average_grade }}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Highest Grade</div>
            <div class="stat-value">{{ highest_grade }}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Passed</div>
            <div class="stat-value">{{ passed_count }}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Failed</div>
            <div class="stat-value">{{ failed_count }}</div>
        </div>
    </div>

    {% if error %}
    <div class="error" role="alert">{{ error }}</div>
    {% endif %}

    <form class="add-form" method="post" action="{{ url_for('index') }}">
        <label>
            Student Name
            <input type="text" name="name" placeholder="e.g. Alice">
        </label>
        <label>
            Grade
            <input type="text" name="grade" placeholder="0-100">
        </label>
        <button type="submit">Add Student</button>
    </form>

    <table>
        <thead>
            <tr>
                <th>ID</th>
                <th>Student Name</th>
                <th>Grade</th>
                <th>Status</th>
                <th>Action</th>
            </tr>
        </thead>
        <tbody>
            {% for student in students %}
            <tr>
                <td>{{ student.id }}</td>
                <td>{{ student.name }}</td>
                <td>{{ student.grade }}</td>
                <td class="{{ 'status-passed' if student.status == 'Passed' else 'status-failed' }}">
                    {{ student.status }}
                </td>
                <td>
                    <form class="inline-form" method="post" action="{{ url_for('delete_student', student_id=student.id) }}">
                        <button type="submit" class="btn-delete">Delete</button>
                    </form>
                </td>
            </tr>
            {% else %}
            <tr>
                <td colspan="5">No students registered yet.</td>
            </tr>
            {% endfor %}
        </tbody>
    </table>
</body>
</html>
"""


def render_page(error=None):
    grades = [student["grade"] for student in students]
    enriched_students = [
        {**student, "status": get_status(student["grade"])} for student in students
    ]
    passed_count = sum(1 for student in enriched_students if student["status"] == "Passed")
    failed_count = len(enriched_students) - passed_count
    avg = calculate_average(grades)
    formatted_avg = round(avg, 2) if grades else 0

    return render_template_string(
        HTML_TEMPLATE,
        students=enriched_students,
        total_students=len(students),
        average_grade=formatted_avg,
        highest_grade=get_highest_grade(grades),
        passed_count=passed_count,
        failed_count=failed_count,
        error=error,
    )


@app.route("/", methods=["GET", "POST"])
def index():
    global next_student_id

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        raw_grade = request.form.get("grade", "").strip()

        if not name:
            return render_page(error="Student name cannot be empty.")

        try:
            grade = int(raw_grade)
        except ValueError:
            return render_page(error="Grade must be a valid integer between 0 and 100.")

        if not is_valid_grade(grade):
            return render_page(error="Grade must be between 0 and 100.")

        students.append({"id": next_student_id, "name": name, "grade": grade})
        next_student_id += 1
        return redirect(url_for("index"))

    return render_page()


@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    students[:] = [student for student in students if student["id"] != student_id]
    return redirect(url_for("index"))


@app.route("/api/students", methods=["GET"])
def api_students():
    return jsonify(students)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
