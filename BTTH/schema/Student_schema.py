from pydantic import BaseModel
from schema.Department_schema import DepartmentResponse
class StudentResponse(BaseModel):
    id : int
    name : str
    status : str
    department_id : DepartmentResponse