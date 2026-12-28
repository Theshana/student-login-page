from fastapi import FastAPI
import pymysql 
app = FastAPI()

def get_connection():

    return pymysql.connect(
        host="localhost",
        user="root",
        password="root",
        port=3306,
        database="student_db",
        cursorclass=pymysql.cursors.DictCursor
    )

@app.post("/students")
def add_student(name: str, age: int, course: str):

    con = get_connection()
    cursor = con.cursor()

    query = """
        INSERT INTO students (name, age, course)
        VALUES (%s, %s, %s)
    """

    cursor.execute(query, (name, age, course))
    con.commit()

    cursor.close()
    con.close()

    return {
        "message": "Student inserted successfully"
    }
@app.get("/students")
def get_students():

    con = get_connection()
    cursor = con.cursor()

    cursor.execute("SELECT * FROM students")

    result = cursor.fetchall()

    cursor.close()
    con.close()

    return 