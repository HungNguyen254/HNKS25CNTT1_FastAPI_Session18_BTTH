from sqlalchemy.orm import Session
from Models import student_model,course_model,enrollment_model
from schema import enroll_schema
def handle_response_student(student_id:int,db=Session):
    find_student = db.query(student_model.StudentModel).filter(student_model.StudentModel.id == student_id).first()
    if not find_student:
        return False
    return find_student
def handle_create_new_enrollment(new_info:enroll_schema.enrollmentCreate,db=Session):
    find_student = db.query(student_model.StudentModel).filter(student_model.StudentModel.id == new_info.student_id).first()
    if find_student:
        return False
    if find_student.status != 'ACTIVE':
        return False
    find_course = db.query(course_model.CourseModel).filter(course_model.CourseModel.id == new_info.course_id).first()
    if find_course:
        return False
    if find_course.status != 'OPEN':
        return False
    find_enroll = db.query(enrollment_model.EnrollmentModel).filter(enrollment_model.EnrollmentModel.student_id == new_info.student_id).first() and db.query(enrollment_model.EnrollmentModel).filter(enrollment_model.EnrollmentModel.course_id == new_info.course_id).first()
    if find_enroll:
        return False
    new_enroll = enrollment_model.EnrollmentModel(
        student_id = new_info.student_id,
        course_id = new_info.course_id
    )
    db.add(new_enroll)
    db.commit()
    db.refresh(new_enroll)
    return True