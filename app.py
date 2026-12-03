
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

DB_NAME = "taskflow.db"

STATUSES = ["To Do", "In Progress", "Done"]
PRIORITIES = ["High", "Medium", "Low"]


def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def create_tables():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS stories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            priority TEXT NOT NULL,
            status TEXT DEFAULT 'To Do',
            sprint TEXT DEFAULT ''
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS sprints (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            goal TEXT NOT NULL
        )
    """)

    # Create a sample sprint if none exists
    count = conn.execute(
        "SELECT COUNT(*) FROM sprints"
    ).fetchone()[0]

    if count == 0:
        conn.execute("""
            INSERT INTO sprints (name, goal)
            VALUES (?, ?)
        """, (
            "Sprint 1",
            "Build basic task management features"
        ))

    conn.commit()
    conn.close()


@app.route("/", methods=["GET", "POST"])
def home():

    message = ""

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        priority = request.form.get("priority", "")
        sprint = request.form.get("sprint", "")

        if not title:
            message = "User story title is required!"

        elif not description:
            message = "User story description is required!"

        elif priority not in PRIORITIES:
            message = "Select a valid priority!"

        else:
            conn = get_db()

            valid_sprint = conn.execute(
                "SELECT name FROM sprints WHERE name = ?",
                (sprint,)
            ).fetchone()

            if sprint and not valid_sprint:
                message = "Invalid sprint selected!"

            else:
                conn.execute("""
                    INSERT INTO stories
                    (title, description, priority, status, sprint)
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    title,
                    description,
                    priority,
                    "To Do",
                    sprint
                ))

                conn.commit()
                message = "User story added successfully!"

            conn.close()

    conn = get_db()

    stories = conn.execute(
        "SELECT * FROM stories ORDER BY id DESC"
    ).fetchall()

    sprints = conn.execute(
        "SELECT * FROM sprints ORDER BY id"
    ).fetchall()

    total = len(stories)

    done = sum(
        1 for story in stories
        if story["status"] == "Done"
    )

    in_progress = sum(
        1 for story in stories
        if story["status"] == "In Progress"
    )

    todo = sum(
        1 for story in stories
        if story["status"] == "To Do"
    )

    conn.close()

    return render_template(
        "index.html",
        stories=stories,
        sprints=sprints,
        statuses=STATUSES,
        priorities=PRIORITIES,
        message=message,
        total=total,
        done=done,
        in_progress=in_progress,
        todo=todo
    )


@app.route("/update/<int:story_id>", methods=["POST"])
def update_status(story_id):

    status = request.form.get("status")

    if status not in STATUSES:
        return redirect("/")

    conn = get_db()

    conn.execute("""
        UPDATE stories
        SET status = ?
        WHERE id = ?
    """, (status, story_id))

    conn.commit()
    conn.close()

    return redirect("/")


@app.route("/delete/<int:story_id>", methods=["POST"])
def delete_story(story_id):

    conn = get_db()

    conn.execute(
        "DELETE FROM stories WHERE id = ?",
        (story_id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")


if __name__ == "__main__":
    create_tables()
    app.run(debug=True)
