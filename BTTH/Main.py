"""
Khóa ngoại liên kết sinh viên với phòng ban đặt ở bảng student
quan hệ giữa sinh viên và kháo học cần danh sách trung gian enrollment
"""
from fastapi import FastAPI 
from database.database import Base , engine
import Models
from routers.router_response import router as project_router 

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(project_router)

@app.get("/")
def home():
    return {"message" : "Dữ liệu thành công"}
