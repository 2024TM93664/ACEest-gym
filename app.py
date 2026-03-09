from flask import Flask, render_template, request, session, redirect, url_for
import sqlite3
from datetime import datetime, date

app = Flask(__name__)
app.secret_key = 'secret_key'
DB_NAME = "aceest_fitness.db"

programs = {
    "Fat Loss (FL)": {"factor": 22},
    "Muscle Gain (MG)": {"factor": 35},
    "Beginner (BG)": {"factor": 26}
}

# DATABASE
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    # Users
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password TEXT,
            role TEXT
        )
    """)

    # Clients
    cur.execute("""
        CREATE TABLE IF NOT EXISTS clients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            age INTEGER,
            height REAL,
            weight REAL,
            program TEXT,
            calories INTEGER,
            target_weight REAL,
            target_adherence INTEGER,
            membership_status TEXT,
            membership_end TEXT
        )
    """)

    # Progress
    cur.execute("""
        CREATE TABLE IF NOT EXISTS progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client_name TEXT,
            week TEXT,
            adherence INTEGER
        )
    """)

    # Workouts
    cur.execute("""
        CREATE TABLE IF NOT EXISTS workouts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client_name TEXT,
            date TEXT,
            workout_type TEXT,
            duration_min INTEGER,
            notes TEXT
        )
    """)

    # Add default admin if not exists
    cur.execute("SELECT * FROM users WHERE username='admin'")
    if not cur.fetchone():
        cur.execute("INSERT INTO users VALUES ('admin','admin','Admin')")

    conn.commit()
    conn.close()

init_db()

# LOGIN 
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        conn = sqlite3.connect(DB_NAME)
        cur = conn.cursor()
        cur.execute("SELECT role FROM users WHERE username=? AND password=?", (username, password))
        row = cur.fetchone()
        conn.close()
        if row:
            session['user'] = username
            session['role'] = row[0]
            return redirect(url_for('dashboard'))
        else:
            return render_template('login.html', error='Invalid credentials')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# DASHBOARD
@app.route('/')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("SELECT name FROM clients ORDER BY name")
    clients = [row[0] for row in cur.fetchall()]
    summary = ""
    workouts = []
    if 'client' in session:
        cur.execute("SELECT * FROM clients WHERE name=?", (session['client'],))
        client = cur.fetchone()
        if client:
            summary = f"Name: {client[1]}\nProgram: {client[5]}\nCalories: {client[6]}\nMembership: {client[9]}"
        cur.execute("SELECT date, workout_type, duration_min, notes FROM workouts WHERE client_name=? ORDER BY date DESC", (session['client'],))
        workouts = cur.fetchall()
    conn.close()
    return render_template('dashboard.html', clients=clients, role=session['role'], summary=summary, workouts=workouts)

# CLIENT MANAGEMENT
@app.route('/add_client', methods=['POST'])
def add_client():
    if 'user' not in session:
        return redirect(url_for('login'))
    name = request.form.get('name')
    if name:
        conn = sqlite3.connect(DB_NAME)
        cur = conn.cursor()
        cur.execute("INSERT OR IGNORE INTO clients (name, membership_status) VALUES (?, ?)", (name, 'Active'))
        conn.commit()
        conn.close()
    return redirect(url_for('dashboard'))

@app.route('/load_client', methods=['POST'])
def load_client():
    if 'user' not in session:
        return redirect(url_for('login'))
    name = request.form.get('client')
    session['client'] = name
    return redirect(url_for('dashboard'))

# MEMBERSHIP
@app.route('/check_membership', methods=['POST'])
def check_membership():
    if 'user' not in session or 'client' not in session:
        return redirect(url_for('login'))
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("SELECT membership_status, membership_end FROM clients WHERE name=?", (session['client'],))
    row = cur.fetchone()
    conn.close()
    status = row[0] if row else 'N/A'
    end = row[1] if row and row[1] else 'N/A'
    return render_template('membership.html', client=session['client'], status=status, end=end)

# WORKOUTS
@app.route('/add_workout', methods=['GET', 'POST'])
def add_workout():
    if 'user' not in session or 'client' not in session:
        return redirect(url_for('login'))
    if request.method == 'POST':
        date_val = request.form.get('date')
        workout_type = request.form.get('workout_type')
        duration = request.form.get('duration')
        notes = request.form.get('notes')
        conn = sqlite3.connect(DB_NAME)
        cur = conn.cursor()
        cur.execute("INSERT INTO workouts (client_name, date, workout_type, duration_min, notes) VALUES (?, ?, ?, ?, ?)",
                    (session['client'], date_val, workout_type, duration, notes))
        conn.commit()
        conn.close()
        return redirect(url_for('dashboard'))
    return render_template('add_workout.html', client=session['client'])

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5001, debug=True)