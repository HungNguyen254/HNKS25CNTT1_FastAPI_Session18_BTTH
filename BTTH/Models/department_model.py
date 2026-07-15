from database.database import Base
from sqlalchemy import Column,String,Integer,ForeignKey
from sqlalchemy.orm import relationship
class DepartmentModel(Base):
    __tablename__ = 'departments'
    id = Column(Integer,primary_key=True,autoincrement=True)
    name = Column(String(50),nullable=False)
    students = relationship('StudentModel',back_populates='department')
