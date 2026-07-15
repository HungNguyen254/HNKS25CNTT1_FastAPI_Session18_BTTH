from database.database import Base
from sqlalchemy import Column,String,Integer,ForeignKey
from sqlalchemy.orm import relationship
from Models.department_model import *
class StudentModel(Base):
    __tablename__ = 'student'
    id = Column(Integer,primary_key=True,autoincrement=True)
    name = Column(String(50),nullable=False)
    status = Column(String(50),default='ACTIVE')
    department_id = Column(Integer,ForeignKey('departments.id'))
    department = relationship('DepartmentModel',back_populates='students')
    enrollment = relationship('EnrollmentModel',back_populates='students')
