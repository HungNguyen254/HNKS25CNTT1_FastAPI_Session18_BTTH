from pydantic import BaseModel
from schema.Department_schema import DepartmentResponse
class enrollmentResponse(BaseModel):
    id : int
    student_id: int
    course_id : int
class enrollmentCreate(BaseModel):
    student_id: int
    course_id : int