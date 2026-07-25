import sqlite3

conn = sqlite3.connect("registration.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(

id INTEGER PRIMARY KEY AUTOINCREMENT,

name TEXT,

roll TEXT,

branch TEXT,

semester INTEGER,

cgpa REAL

)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS courses(

id INTEGER PRIMARY KEY AUTOINCREMENT,

course TEXT,

min_cgpa REAL,

semester INTEGER

)
""")

cursor.execute("SELECT COUNT(*) FROM courses")

count = cursor.fetchone()[0]

if count == 0:

    courses = [

        ("Data Mining",7.0,5),

        ("Machine Learning",7.5,6),

        ("Cloud Computing",6.5,5),

        ("Deep Learning",8.0,7),

        ("Artificial Intelligence",7.0,5),

        ("Big Data Analytics",7.2,6)

    ]

    cursor.executemany(
        "INSERT INTO courses(course,min_cgpa,semester) VALUES(?,?,?)",
        courses
    )

conn.commit()

conn.close()

print("Database Ready")