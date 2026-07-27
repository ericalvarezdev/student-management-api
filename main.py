from fastapi import FastAPI
from models import Student

app = FastAPI(
    title="Student Management API",
    description="Simple API to manage students.",
    version="1.0.0"
)

students = [
    {
        "id": 1,
        "name": "Eric",
        "age": 24
    },
    {
        "id": 2,
        "name": "Anna",
        "age": 21
    }
]


@app.get("/")
def home():
    return {
        "message": "Welcome to Student Management API!"
    }


@app.get("/students")
def get_students():
    return students


@app.get("/students/{student_id}")
def get_student(student_id: int):

    for student in students:

        if student["id"] == student_id:
            return student

    return {
        "error": "Student not found"
    }


@app.post("/students")
def add_student(student: Student):

    students.append(student.model_dump())

    return {
        "message": "Student added successfully",
        "student": student
    }


@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):

    for index, student in enumerate(students):

        if student["id"] == student_id:

            students[index] = updated_student.model_dump()

            return {
                "message": "Student updated",
                "student": updated_student
            }

    return {
        "error": "Student not found"
    }


@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    for student in students:

        if student["id"] == student_id:

            students.remove(student)

            return {
                "message": "Student deleted"
            }

    return {
        "error": "Student not found"
    }