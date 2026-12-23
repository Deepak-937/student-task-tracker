
from flask import Flask, request, redirect
from html import escape

app = Flask(__name__)

# Store tasks temporarily in a list
tasks = []
next_id = 1

@app.route("/", methods=["GET", "POST"])
def home():
    global next_id

    # Feature 1: Add a task
    if request.method == "POST":
        task_name = request.form.get("task", "").strip()

        if task_name:
            tasks.append({
                "id": next_id,
                "name": task_name,
                "completed": False
            })
            next_id += 1

        return redirect("/")

    # Feature 2: Display all tasks
    items = ""

    for task in tasks:
        status = "Completed" if task["completed"] else "Pending"
        task_name = escape(task["name"])

        items += f"""
        <li>
            {task_name} - {status}

            <form action="/complete/{task['id']}" method="post"
                  style="display:inline">
                <button type="submit">Complete</button>
            </form>

            <form action="/delete/{task['id']}" method="post"
                  style="display:inline">
                <button type="submit">Delete</button>
            </form>
        </li>
        """

    return f"""
    <html>
    <head>
        <title>Student Task Tracker</title>
    </head>

    <body style="font-family:Arial; margin:40px">

        <h1>Student Task Tracker - Version 2</h1>
        <p>Welcome! Manage your daily tasks easily.</p>

        <h2>Add New Task</h2>

        <form method="post">
            <input name="task"
                   placeholder="Enter your task"
                   required>

            <button type="submit">Add Task</button>
        </form>

        <h2>My Tasks</h2>

        <ul>{items}</ul>

    </body>
    </html>
    """

# Feature 3: Mark task as completed
@app.route("/complete/<int:task_id>", methods=["POST"])
def complete_task(task_id):

    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            break

    return redirect("/")

# Feature 4: Delete a task
@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):

    global tasks

    tasks = [
        task for task in tasks
        if task["id"] != task_id
    ]

    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)