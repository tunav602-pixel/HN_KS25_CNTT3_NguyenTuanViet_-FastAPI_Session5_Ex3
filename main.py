from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"}
]
courses = [
    {"id": 1, "name": "FastAPI Basic", "capacity": 2},
    {"id": 2, "name": "Python OOP", "capacity": 2}
]
registrations = [
    {"id": 1, "student_id": 1, "course_id": 1},
    {"id": 2, "student_id": 2, "course_id": 1}
]

class CreateRegistration(BaseModel):
    id: int
    student_id: int = Field(..., ge=0, description="Mời bạn nhập mã sinh viên: ")
    course: int = Field(..., ge=0, description="Mời bạn nhập mã khóa học: ")

@app.post("/registration")
def post_registration(payload: CreateRegistration):
    #Check sinh viên tồn tại lhoong
    students_exist = any(s["id"] == payload.student_id for s in students)
    if not students_exist:
        raise HTTPException(
            status_code=404,
            detail="Student Not Found"
        )
    
    # Check course id tôn tại
    course = next((id for id in courses if id["id"] == payload.course), None)
    if not course:
        return HTTPException(
            status_code=404,
            detail="Course not found"
        )
    # Check sinh viên đã có khóa học ch
    is_duplicated = any(r["student_id"] == payload.student_id and r["course"] == payload.course for r in registrations)
    if is_duplicated:
        raise HTTPException(
            status_code=400,
            detail="Student already registered this course"
        )
    
    #Check sĩ số
    current_enrolled = sum(1 for r in registrations if r["course_id"] == payload.course)
    if current_enrolled >= course["capacity"]:
        raise HTTPException(
            status_code=400,
            detail="Course is full"
        )
    # Thêm
    new_id = registrations[-1]["id"] + 1 if registrations else 1
    new_res = {
        "id": new_id,
        "student_id": payload.student_id,
        "course": payload.course    
    }

    registrations.append(new_res)
    #Out put
    return {
        "data": new_res
    }

    

