from flask import Flask, render_template, request
import sqlite3
from datetime import datetime

app = Flask(__name__)

DB_NAME = "aceest_fitness.db"

programs = {
    "Fat Loss (FL)": {"factor": 22},
    "Muscle Gain (MG)": {"factor": 35},
    "Beginner (BG)": {"factor": 26}
}

# ---------- DATABASE ----------
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS clients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            age INTEGER,
            weight REAL,
            program TEXT,
            calories INTEGER
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client_name TEXT,
            week TEXT,
            adherence INTEGER
        )
    """)

    conn.commit()
    conn.close()

init_db()


# ---------- HOME ----------
@app.route("/", methods=["GET", "POST"])
def index():
    summary = ""

    if request.method == "POST":
        action = request.form.get("action")
        name = request.form.get("name")
        age = request.form.get("age")
        weight = request.form.get("weight")
        program = request.form.get("program")
        adherence = request.form.get("adherence")

        conn = sqlite3.connect(DB_NAME)
        cur = conn.cursor()

        # SAVE CLIENT
        if action == "save_client":

            calories = int(float(weight) * programs[program]["factor"])

            cur.execute("""
                INSERT OR REPLACE INTO clients
                (name, age, weight, program, calories)
                VALUES (?, ?, ?, ?, ?)
            """, (name, age, weight, program, calories))

            conn.commit()
            summary = "Client data saved successfully."

        # LOAD CLIENT
        elif action == "load_client":

            cur.execute("SELECT * FROM clients WHERE name=?", (name,))
            row = cur.fetchone()

            if row:
                _, name, age, weight, program, calories = row

                summary = f"""
CLIENT PROFILE
--------------
Name     : {name}
Age      : {age}
Weight   : {weight} kg
Program  : {program}
Calories : {calories} kcal/day
"""
            else:
                summary = "Client not found."

        # SAVE PROGRESS
        elif action == "save_progress":

            week = datetime.now().strftime("Week %U - %Y")

            cur.execute("""
                INSERT INTO progress (client_name, week, adherence)
                VALUES (?, ?, ?)
            """, (name, week, adherence))

            conn.commit()
            summary = "Weekly progress saved."

        conn.close()

    return render_template("index.html", programs=programs, summary=summary)


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5001, debug=True)