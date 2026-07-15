from database.database import Base
from Models import *
from sqlalchemy import Column,String,Integer,ForeignKey
from sqlalchemy.orm import relationship
class EnrollmentModel(Base):
    __tablename__ = 'enrollment'
    id = Column(Integer,primary_key=True,autoincrement=True)
    student_id = Column(Integer,ForeignKey('student.id'))
    course_id = Column(Integer,ForeignKey('course.id'))
    course = relationship('CourseModel',back_populates='enrollment')
    student = relationship('StudentModel',back_populates='enrollment')