from fastapi import APIRouter,Depends,status,HTTPException
from sqlalchemy.orm import Session
from schema import Student_schema,enroll_schema
from services import service_response
from database import database
router = APIRouter(
    prefix='/student',
    tags=['Student']
)
@router.get('/{student_id}',response_model=Student_schema.StudentResponse)
async def response_find_student(student_id:int,db:Session = Depends(database.get_db)):
    check = service_response.handle_response_student(student_id=student_id,db=db)
    if check == False:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='ID student not found')
    return check
@router.post('/',response_model=enroll_schema.enrollmentResponse)
async def response_find_student(new_info:enroll_schema.enrollmentCreate,db:Session = Depends(database.get_db)):
    new_enroll = service_response.handle_create_new_enrollment(new_info=new_info,db=db)
    if new_enroll == False:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="error")
    return new_enroll