
from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# Connect to MySQL
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Aishu@2607",
        database="student_app",
        port=3306
    )

# Display registration page
@app.route("/")
def home():
    return render_template("index.html")

# Register student
@app.route("/register", methods=["POST"])
def register():

    name = request.form["name"]
    student_id = request.form["student_id"]
    class_name = request.form["class_name"]
    section = request.form["section"]
    roll_number = request.form["roll_number"]

    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO students
    (name, student_id, class_name, section, roll_number)
    VALUES (%s, %s, %s, %s, %s)
    """

    cursor.execute(query, (
        name,
        student_id,
        class_name,
        section,
        roll_number
    ))

    connection.commit()

    cursor.close()
    connection.close()

    return redirect("/")
@app.route("/fingerprint", methods=["GET", "POST"])
def fingerprint():
    connection = get_db_connection()
    cursor = connection.cursor()

    if request.method == "POST":
        student_id = request.form["student_id"]

        cursor.execute(
            "UPDATE students SET fingerprint_status = %s WHERE id = %s",
            ("Registered (Simulated)", student_id)
        )

        connection.commit()
        cursor.close()
        connection.close()

        return redirect("/fingerprint")

    cursor.execute("SELECT id, name, class_name FROM students")
    students = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("fingerprint.html", students=students)
# Attendance Marking
@app.route("/attendance", methods=["GET", "POST"])
def attendance():

    connection = get_db_connection()
    cursor = connection.cursor()

    if request.method == "POST":

        student_id = request.form["student_id"]
        status = request.form["status"]

        query = """
        INSERT INTO attendance
        (student_id, attendance_date, status)
        VALUES (%s, CURDATE(), %s)
        """

        cursor.execute(query, (student_id, status))

        connection.commit()
        cursor.close()
        connection.close()

        return redirect("/attendance")

    cursor.execute("SELECT id, name, class_name FROM students")
    students = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("attendance.html", students=students)
if __name__ == "__main__":
    app.run(debug=True)
