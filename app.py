from flask import Flask, redirect, render_template_string, request, url_for

app = Flask(__name__)

students = []

HTML_TEMPLATE = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>Student Grade Manager</title>
    <style>
        body { font-family: system-ui, -apple-system, sans-serif; max-width: 760px; margin: 2rem auto; padding: 0 1rem; color: #1f2937; }
        h1 { color: #111827; }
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
    return render_template_string(HTML_TEMPLATE, students=students)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
