from flask import Flask, render_template, request
from recommendation import recommend_courses
from chatbot import chatbot_response
import sqlite3

app = Flask(__name__)


@app.route("/")
def home():

    conn = sqlite3.connect("registration.db")
    cursor = conn.cursor()

    cursor.execute("SELECT course FROM courses")

    courses = cursor.fetchall()

    conn.close()

    return render_template(
        "index.html",
        courses=courses
    )


@app.route("/check", methods=["POST"])
def check():

    name = request.form["name"]
    roll = request.form["roll"]
    branch = request.form["branch"]
    semester = int(request.form["semester"])
    cgpa = float(request.form["cgpa"])
    selected_course = request.form["course"]

    conn = sqlite3.connect("registration.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students(name,roll,branch,semester,cgpa)
        VALUES(?,?,?,?,?)
    """, (name, roll, branch, semester, cgpa))

    cursor.execute("""
        SELECT min_cgpa,semester
        FROM courses
        WHERE course=?
    """, (selected_course,))

    course = cursor.fetchone()

    eligible = False

    if course:

        min_cgpa = course[0]
        min_sem = course[1]

        if cgpa >= min_cgpa and semester >= min_sem:
            eligible = True

        recommended = recommend_courses(
            branch,
            semester,
            cgpa
        )

    conn.commit()
    conn.close()

    return render_template(
        "result.html",
        name=name,
        course=selected_course,
        eligible=eligible,
        recommendations=recommended
    )
from flask import jsonify

@app.route("/chat")
def chat():

    return render_template("chat.html")


@app.route("/ask", methods=["POST"])
def ask():

    message = request.form["message"]

    reply = chatbot_response(message)

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)