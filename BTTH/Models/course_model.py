from database.database import Base
from Models import *
from sqlalchemy import Column,String,Integer,ForeignKey
from sqlalchemy.orm import relationship
class CourseModel(Base):
    __tablename__ = 'course'
    id = Column(Integer,primary_key=True,autoincrement=True)
    name = Column(String(50),nullable=False)
    status = Column(String(50),default='OPEN')
    enrollment = relationship('EnrollmentModel',back_populates='course')
    