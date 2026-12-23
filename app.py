from random import sample

from ml_model.predict import predict
from flask import Flask, render_template, request, redirect
import sqlite3
import os
import hashlib

app = Flask(__name__)

# Upload folder
UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Home route
@app.route('/')
def home():
    return "Welcome to Secure Digital Evidence System"


# REGISTER
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
        conn.close()

        return "User Registered Successfully"

    return render_template('register.html')


# LOGIN + DASHBOARD IN SAME PAGE
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        user = cursor.fetchone()

        conn.close()

        if user:
            return redirect('/dashboard')
        else:
            return "Invalid Login"

    return render_template('login.html', logged_in=False)


# FILE UPLOAD
@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        file = request.files['file']

        if file:
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)
           
            with open(filepath, "rb") as f:
                file_data = f.read()
                file_hash = hashlib.sha256(file_data).hexdigest()

            # Sample input for ANN model
            sample = [5.1, 3.5, 1.4, 0.2]

            # Get prediction
            result = predict(sample)

            return render_template(
                "upload.html",
                uploaded=True,
                prediction=result,
                file_hash=file_hash
            )

    return render_template(
        "upload.html",
        uploaded=False
    )

@app.route('/dashboard')
def dashboard():

    files = [
        {
            "id": "EV-1042",
            "filename": "disk_image.img",
            "prediction": "Original",
            "date": "02-09-2026"
        },
        {
            "id": "EV-1041",
            "filename": "call_log.csv",
            "prediction": "Original",
            "date": "02-09-2026"
        }
    ]

    return render_template(
        "dashboard.html",
        username="Akhil Sharma",
        hash="e3b0c44298fc1c149afbf4c8996fb924",
        total_files=2,
        verified=2,
        pending=0,
        alerts=0,
        files=files
    )


@app.route("/ledger")
def ledger():

    records = [
        {
            "id": "EV001",
            "filename": "password.txt",
            "uploaded_by": "Akhil",
            "date": "02-09-2026",
            "hash": "90bd06a9ae267fbb0658...",
            "status": "Verified"
        },
        {
            "id": "EV002",
            "filename": "report.pdf",
            "uploaded_by": "Akhil",
            "date": "02-09-2026",
            "hash": "ab56f7819dfc3a12...",
            "status": "Verified"
        }
    ]

    return render_template("ledger.html", records=records)

@app.route("/verification")
def verification():

    records = [
        {
            "id": "EV001",
            "filename": "password.txt",
            "stored_hash": "90bd06a9ae267fbb0658...",
            "current_hash": "90bd06a9ae267fbb0658...",
            "status": "Verified",
            "verified_on": "02-09-2026 10:30 AM"
        },
        {
            "id": "EV002",
            "filename": "report.pdf",
            "stored_hash": "ab56f7819dfc3a12...",
            "current_hash": "cc7812459ab2d456...",
            "status": "Tampered",
            "verified_on": "02-09-2026 10:45 AM"
        }
    ]

    return render_template("verification.html", records=records)

@app.route("/users")
def users():

    users_list = [
        {
            "id": 1,
            "username": "Akhil",
            "role": "Administrator",
            "status": "Active"
        },
        {
            "id": 2,
            "username": "Navya",
            "role": "Investigator",
            "status": "Active"
        },
        {
            "id": 3,
            "username": "Lohith",
            "role": "Analyst",
            "status": "Inactive"
        }
    ]

    return render_template("users.html", users=users_list)

@app.route("/reports")
def reports():

    report = {
        "accuracy": "98.4%",
        "precision": "97.8%",
        "recall": "98.1%",
        "f1_score": "97.9%"
    }

    datasets = [
        {"name": "NSL-KDD", "accuracy": "98.5%"},
        {"name": "Malware", "accuracy": "97.6%"},
        {"name": "CICIDS2017", "accuracy": "99.1%"},
        {"name": "Phishing", "accuracy": "98.2%"}
    ]

    return render_template(
        "reports.html",
        report=report,
        datasets=datasets
    )

@app.route("/logout")
def logout():
    return redirect("/login")

# RUN APP
if __name__ == '__main__':
    app.run(debug=True)