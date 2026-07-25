import os
import sqlite3
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-3.5-flash-lite")


def chatbot_response(message):

    conn = sqlite3.connect("registration.db")
    cursor = conn.cursor()

    # Get all courses from database
    cursor.execute("""
        SELECT course, min_cgpa, semester
        FROM courses
    """)

    courses = cursor.fetchall()

    # Get latest registered student
    cursor.execute("""
        SELECT name, branch, semester, cgpa
        FROM students
        ORDER BY id DESC
        LIMIT 1
    """)

    student = cursor.fetchone()

    conn.close()

    # Convert course data to readable text
    course_info = ""

    for c in courses:
        course_info += (
            f"- {c[0]} | Minimum CGPA: {c[1]} | Semester: {c[2]}\n"
        )

    if student:

        student_info = f"""
Student Name : {student[0]}
Branch : {student[1]}
Semester : {student[2]}
CGPA : {student[3]}
"""

    else:

        student_info = "No student information available."

    prompt = f"""
You are an AI Registration Assistant.

Only answer questions related to:

• Course Registration
• Eligibility
• Registration Process
• Credit Limits
• Course Recommendation
• FAQs

Use ONLY the following university data.

========== STUDENT ==========

{student_info}

========== COURSES ==========

{course_info}

Rules:

1. Never invent courses.

2. Never invent CGPA requirements.

3. If student asks "Am I eligible",
compare student CGPA and semester with the course.

4. Recommend only available courses.

5. If user asks unrelated questions,
reply politely that you only assist with university registration.

Student Question:

{message}
"""

    try:

        response = model.generate_content(prompt)

        return response.text

    except Exception as e:

        return str(e)