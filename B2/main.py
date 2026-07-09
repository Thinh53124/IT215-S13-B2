from datetime import datetime

from fastapi import Depends, FastAPI, Request
from sqlalchemy.orm import Session

from .database import Base, engine, get_db
from .schema import CreateBoardingSlotRequest, UpdateBoardingSlotRequest
from .user_service import create_boarding_slot_service, delete_boarding_slot_service, get_all_boarding_slots_service, get_one_boarding_slot_service, update_boarding_slot_service

Base.metadata.create_all(bind=engine) # type: ignore

app = FastAPI()

@app.get("/boarding-slots")
def get_all_boarding_slots(request: Request, db: Session = Depends(get_db)):
    list_boarding_slot_db = get_all_boarding_slots_service(db=db)

    return {
        "statusCode": 200,
        "message": "Lấy danh sách thành công",
        "error": None,
        "data": list_boarding_slot_db,
        "path": request.url.path,
        "timestamp": datetime.now()
    }

@app.get("/boarding-slots/{slot_id}")
def get_one_boarding_slot(slot_id: int, request: Request, db: Session = Depends(get_db)):
    find_boarding_slot_db = get_one_boarding_slot_service(slot_id=slot_id, db=db)

    return {
        "statusCode": 200,
        "message": "Lấy chi tiết khoang lưu trú thành công",
        "error": None,
        "data": find_boarding_slot_db,
        "path": request.url.path,
        "timestamp": datetime.now()
    }


@app.post("/boarding-slots")
def create_boarding_slot(new_boarding_slot: CreateBoardingSlotRequest, request: Request, db: Session = Depends(get_db)):
    new_boarding_slot_db = create_boarding_slot_service(new_boarding_slot=new_boarding_slot, db=db)

    return {
        "statusCode": 200,
        "message": "Thêm khoang lưu trú thành công",
        "error": None,
        "data": new_boarding_slot_db,
        "path": request.url.path,
        "timestamp": datetime.now()
    }


@app.put("/boarding-slots/{slot_id}")
def update_boarding_slot(slot_id: int, update_data: UpdateBoardingSlotRequest, request: Request, db: Session = Depends(get_db)):
    update_boarding_slot_db = update_boarding_slot_service(slot_id=slot_id, update_data=update_data, db=db)

    return {
        "statusCode": 200,
        "message": "Cập nhật khoang lưu trú thành công",
        "error": None,
        "data": update_boarding_slot_db,
        "path": request.url.path,
        "timestamp": datetime.now()
    }


@app.delete("/boarding-slots/{slot_id}")
def delete_boarding_slot(slot_id: int, request: Request, db: Session = Depends(get_db)):
    delete_boarding_slot_service(slot_id=slot_id, db=db)

    return {
        "statusCode": 200,
        "message": "Xóa khoang lưu trú thành công",
        "error": None,
        "data": None,
        "path": request.url.path,
        "timestamp": datetime.now()
    }