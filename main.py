from typing import List
from fastapi import FastAPI, HTTPException, status
from model import StudentCreate, StudentResponse

app=FastAPI(title="practice api")

students={}
next_id=1


@app.post("/students", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def create_student(student: StudentCreate):
    global next_id
    if any(s["email"].lower() == student.email.lower() for s in students.values()):
        raise HTTPException(status_code=409, detail="Email already registered")
    data = student.model_dump(exclude={"password", "confirm_password"})
    data["id"] = next_id
    students[next_id] = data
    next_id+=1
    return data

@app.get("/students", response_model=List[StudentResponse])
def list_students():
    return list(students.values())

@app.get("/students/{student_id}", response_model=StudentResponse)
def get_student(student_id: int):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")
    return students[student_id]

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    if students.pop(student_id, None) is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"message": "Student deleted"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)