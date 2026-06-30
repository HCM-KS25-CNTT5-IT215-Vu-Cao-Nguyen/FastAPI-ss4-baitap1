from fastapi import FastAIP, HTTPException
from pydantic import BaseModel, EmailStr, Field

app = FastAIP()

students = [
    {
        "full_name": "Existing User",
        "email": "existing@gmail.com",
        "age": 21,
        "course": "python",
        "phone": "0123456789"
    }
]


class Student(BaseModel):
    full_name: str = Field(..., min_length = 3)
    email: EmailStr
    age: int
    course: str
    phone: str

@app.post("/students")
def create_student(student: Student):

    for student in students:
        if student["email"] == student.email:
            raise HTTPException(
                status_code = 400,
                detail = "Email này đã tồn tại"
            )
        
    students.append(student.model_dump())

    return {
        "status": "success",
        "message": "Thêm sinh viên thành công",
        "student": student
    }