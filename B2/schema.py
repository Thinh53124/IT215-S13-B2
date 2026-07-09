from typing import Literal

from pydantic import BaseModel, Field

class CreateBoardingSlotRequest(BaseModel):
    slot_number: str
    room_size: Literal["SMALL", "MEDIUM", "LARGE"]
    price_per_day: float = Field(gt=0)
    status: Literal["VACANT", "OCCUPIED"] = "VACANT"

class BoardingSlotResponse(BaseModel):
    id: int
    slot_number: str
    room_size: str
    price_per_day: float
    status: str

    class Config:
        from_attributes = True

class UpdateBoardingSlotRequest(BaseModel):
    slot_number: str
    room_size: Literal["SMALL", "MEDIUM", "LARGE"]
    price_per_day: float = Field(gt=0)
    status: Literal["VACANT", "OCCUPIED"]