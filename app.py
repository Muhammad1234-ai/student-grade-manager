from flask import Flask, redirect, render_template_string, request, url_for

app = Flask(__name__)

students = []


def calculate_average(grades):
    if not grades:
        return 0
    return round(sum(grades) / len(grades), 2)


def get_highest_grade(grades):
    if not grades:
        return 0
    return max(grades)


def get_student_count(student_list):
    return len(student_list)


HTML_TEMPLATE = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>Student Grade Manager</title>
    <style>
        body { font-family: system-ui, -apple-system, sans-serif; max-width: 760px; margin: 2rem auto; padding: 0 1rem; color: #1f2937; }
        h1 { color: #111827; }
        .stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: 0.75rem; margin-bottom: 1.5rem; }
        .stat-card { background: #f3f4f6; border-radius: 8px; padding: 0.75rem 1rem; }
        .stat-label { font-size: 0.8rem; color: #6b7280; }
        .stat-value { font-size: 1.4rem; font-weight: 700; color: #111827; }
        form { display: flex; gap: 0.75rem; margin-bottom: 1.5rem; flex-wrap: wrap; align-items: flex-end; }
        label { display: flex; flex-direction: column; font-size: 0.9rem; font-weight: 600; gap: 0.25rem; }
        input { padding: 0.45rem 0.65rem; border: 1px solid #d1d5db; border-radius: 6px; }
        button { padding: 0.5rem 1rem; background: #2563eb; color: #fff; border: none; border-radius: 6px; cursor: pointer; font-weight: 600; }
        table { width: 100%; border-collapse: collapse; margin-top: 1rem; }
        th, td { border: 1px solid #e5e7eb; padding: 0.6rem 0.75rem; text-align: left; }
        th { background: #f9fafb; }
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
    </div>

    <form method="post" action="{{ url_for('index') }}">
        <label>
            Student Name
            <input type="text" name="name" placeholder="e.g. Alice" required>
        </label>
        <label>
            Grade
            <input type="number" name="grade" placeholder="0-100" required>
        </label>
        <button type="submit">Add Student</button>
    </form>

    <table>
        <thead>
            <tr>
                <th>Student Name</th>
                <th>Grade</th>
            </tr>
        </thead>
        <tbody>
            {% for student in students %}
            <tr>
                <td>{{ student.name }}</td>
                <td>{{ student.grade }}</td>
            </tr>
            {% else %}
            <tr>
                <td colspan="2">No students registered yet.</td>
            </tr>
            {% endfor %}
        </tbody>
    </table>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name", "")
        grade = int(request.form.get("grade", 0))
        students.append({"name": name, "grade": grade})
        return redirect(url_for("index"))

    grades = [student["grade"] for student in students]
    return render_template_string(
        HTML_TEMPLATE,
        students=students,
        total_students=get_student_count(students),
        average_grade=calculate_average(grades),
        highest_grade=get_highest_grade(grades),
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
