from flask import Flask, request, redirect

app = Flask(__name__)

students = []

@app.route("/")
def home():
    html = """
    <html>
    <head>
        <title>Student Management System</title>
    </head>
    <body>
        <h1>Student Management System</h1>

        <form action="/add" method="POST">
            <input type="text" name="name"
                   placeholder="Enter student name" required>
            <button type="submit">Add Student</button>
        </form>

        <h2>Student List</h2>
        <ul>
    """

    for student in students:
        html += f"<li>{student}</li>"

    html += """
        </ul>
        <p>Application Status: Running</p>
    </body>
    </html>
    """
    return html


@app.route("/add", methods=["POST"])
def add_student():
    name = request.form.get("name")
    if name:
        students.append(name)
    return redirect("/")


@app.route("/health")
def health():
    return {"status": "healthy"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)