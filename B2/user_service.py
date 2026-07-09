from fastapi import HTTPException
from sqlalchemy.orm import Session

from .models import BoardingSlot
from .schema import CreateBoardingSlotRequest, UpdateBoardingSlotRequest


def create_boarding_slot_service(new_boarding_slot: CreateBoardingSlotRequest, db: Session):
    check_boarding_slot = db.query(BoardingSlot).filter(BoardingSlot.slot_number == new_boarding_slot.slot_number).first() # type: ignore

    if check_boarding_slot:
        raise HTTPException(status_code=400, detail="Slot number already exists")

    new_boarding_slot_db = BoardingSlot(
        slot_number=new_boarding_slot.slot_number, # type: ignore
        room_size=new_boarding_slot.room_size, # type: ignore
        price_per_day=new_boarding_slot.price_per_day, # type: ignore
        status=new_boarding_slot.status # type: ignore
    )

    db.add(new_boarding_slot_db)
    db.commit()
    db.refresh(new_boarding_slot_db)

    return new_boarding_slot_db


def get_all_boarding_slots_service(db: Session):
    list_boarding_slot_db = db.query(BoardingSlot).all()

    return list_boarding_slot_db


def get_one_boarding_slot_service(slot_id: int, db: Session):
    find_boarding_slot_db = db.query(BoardingSlot).filter(BoardingSlot.id == slot_id).first() # type: ignore

    if find_boarding_slot_db is None:
        raise HTTPException(status_code=404, detail="Boarding slot not found")

    return find_boarding_slot_db


def update_boarding_slot_service(slot_id: int, update_data: UpdateBoardingSlotRequest, db: Session):
    find_boarding_slot_db = db.query(BoardingSlot).filter(BoardingSlot.id == slot_id).first() # type: ignore

    if find_boarding_slot_db is None:
        raise HTTPException(status_code=404, detail="Boarding slot not found")

    check_boarding_slot = db.query(BoardingSlot).filter(BoardingSlot.slot_number == update_data.slot_number, BoardingSlot.id != slot_id).first() # type: ignore

    if check_boarding_slot:
        raise HTTPException(status_code=400, detail="Slot number already exists")

    update_dict = update_data.model_dump(exclude_unset=True)

    for key, value in update_dict.items():
        setattr(find_boarding_slot_db, key, value)

    db.commit()
    db.refresh(find_boarding_slot_db)

    return find_boarding_slot_db


def delete_boarding_slot_service(slot_id: int, db: Session):
    find_boarding_slot_db = db.query(BoardingSlot).filter(BoardingSlot.id == slot_id).first() # type: ignore

    if find_boarding_slot_db is None:
        raise HTTPException(status_code=404, detail="Boarding slot not found")

    db.delete(find_boarding_slot_db)
    db.commit()

    return {
        "message": "Xóa khoang lưu trú thành công"
    }