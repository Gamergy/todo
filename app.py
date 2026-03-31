from flask import Flask, render_template, request, redirect, url_for, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)

DATA_FILE = "tasks.json"


def load_tasks():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_tasks(tasks):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)


def get_next_id(tasks):
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


@app.route("/")
def index():
    tasks = load_tasks()
    filter_status = request.args.get("filter", "all")

    if filter_status == "active":
        filtered_tasks = [t for t in tasks if not t["completed"]]
    elif filter_status == "completed":
        filtered_tasks = [t for t in tasks if t["completed"]]
    else:
        filtered_tasks = tasks

    total = len(tasks)
    completed = sum(1 for t in tasks if t["completed"])
    active = total - completed

    return render_template(
        "index.html",
        tasks=filtered_tasks,
        filter_status=filter_status,
        total=total,
        completed=completed,
        active=active,
    )


@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()
    priority = request.form.get("priority", "medium")

    if not title:
        return redirect(url_for("index"))

    tasks = load_tasks()
    new_task = {
        "id": get_next_id(tasks),
        "title": title,
        "description": description,
        "priority": priority,
        "completed": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    tasks.append(new_task)
    save_tasks(tasks)
    return redirect(url_for("index"))


@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle_task(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = not task["completed"]
            break
    save_tasks(tasks)
    return redirect(url_for("index"))


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    tasks = load_tasks()
    tasks = [t for t in tasks if t["id"] != task_id]
    save_tasks(tasks)
    return redirect(url_for("index"))


@app.route("/edit/<int:task_id>", methods=["GET", "POST"])
def edit_task(task_id):
    tasks = load_tasks()
    task = next((t for t in tasks if t["id"] == task_id), None)

    if not task:
        return redirect(url_for("index"))

    if request.method == "POST":
        task["title"] = request.form.get("title", "").strip()
        task["description"] = request.form.get("description", "").strip()
        task["priority"] = request.form.get("priority", "medium")
        save_tasks(tasks)
        return redirect(url_for("index"))

    return render_template("edit.html", task=task)


@app.route("/clear_completed", methods=["POST"])
def clear_completed():
    tasks = load_tasks()
    tasks = [t for t in tasks if not t["completed"]]
    save_tasks(tasks)
    return redirect(url_for("index"))


@app.route("/api/tasks")
def api_tasks():
    return jsonify(load_tasks())


if __name__ == "__main__":
    app.run(debug=True)
