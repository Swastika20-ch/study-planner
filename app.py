from flask import Flask, render_template, request, redirect, session
from planner import generate_plan, adjust_plan
from db import get_db, init_db

app = Flask(__name__)
app.secret_key = "secret123"
init_db()


# LOGIN
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        db = get_db()
        user = db.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (request.form["username"], request.form["password"])
        ).fetchone()

        if user:
            session["user_id"] = user["id"]
            return redirect("/dashboard")

    return render_template("login.html")


# REGISTER
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        db = get_db()
        db.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (request.form["username"], request.form["password"])
        )
        db.commit()
        return redirect("/")

    return render_template("register.html")


# DASHBOARD
@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    if "user_id" not in session:
        return redirect("/")

    db = get_db()

    if request.method == "POST":
        plan = generate_plan(
            request.form["subjects"],
            int(request.form["days"]),
            int(request.form["hours"])
        )

        db.execute("DELETE FROM tasks WHERE user_id=?", (session["user_id"],))

        for t in plan:
            db.execute(
                "INSERT INTO tasks (user_id, task, subject, done, date) VALUES (?, ?, ?, ?, ?)",
                (session["user_id"], t["task"], t["subject"], t["done"], t["date"])
            )

        db.commit()

    tasks = db.execute(
        "SELECT * FROM tasks WHERE user_id=?",
        (session["user_id"],)
    ).fetchall()

    total = len(tasks)
    done = sum([t["done"] for t in tasks])
    progress = int((done / total) * 100) if total > 0 else 0

    # ✅ CALENDAR / HISTORY (FIXED)
    history = db.execute(
        """
        SELECT date,
               subject,
               COUNT(*) as total,
               COALESCE(SUM(done), 0) as done
        FROM tasks
        WHERE user_id=?
        GROUP BY date, subject
        ORDER BY date
        """,
        (session["user_id"],)
    ).fetchall()

    return render_template("dashboard.html",
                           tasks=tasks,
                           progress=progress,
                           history=history)


# DONE
@app.route("/done/<int:id>")
def done(id):
    db = get_db()
    db.execute("UPDATE tasks SET done=1 WHERE id=?", (id,))
    db.commit()
    return redirect("/dashboard")


# RESET
@app.route("/reset")
def reset():
    db = get_db()
    db.execute("DELETE FROM tasks WHERE user_id=?", (session["user_id"],))
    db.commit()
    return redirect("/dashboard")


# ADJUST
@app.route("/adjust")
def adjust():
    db = get_db()

    tasks = db.execute(
        "SELECT * FROM tasks WHERE user_id=?",
        (session["user_id"],)
    ).fetchall()

    new_tasks = adjust_plan(tasks)

    db.execute("DELETE FROM tasks WHERE user_id=?", (session["user_id"],))

    for t in new_tasks:
        db.execute(
            "INSERT INTO tasks (user_id, task, subject, done, date) VALUES (?, ?, ?, ?, ?)",
            (session["user_id"], t["task"], t["subject"], t["done"], t["date"])
        )

    db.commit()
    return redirect("/dashboard")


# LOGOUT
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)