from fastapi import FastAPI, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from datetime import datetime
from typing import Optional

from database import *
from models import *
from schemas import *
from userservice import *

app = FastAPI()

Base.metadata.create_all(bind=engine)

def build_response(status_code:int, message:str, error:Optional[str], data, path:str):
    return {
        "statusCode": status_code,
        "message": message,
        "error": error,
        "data": data,
        "path": path,
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }

@app.post("/parking-slots", response_model=ParkingSlotResponse, status_code=status.HTTP_201_CREATED)
def add_slot(slot: ParkingSlotCreate, request: Request, db: Session = Depends(get_db)):
    new_slot = create_parking_slot(slot, db)
    if new_slot is None:
        raise HTTPException(
            status_code=400,
            detail=build_response(400, "Mã vị trí đỗ đã tồn tại", "Bad Request", None, str(request.url))
        )
    if new_slot is False:
        raise HTTPException(
            status_code=500,
            detail=build_response(500, "Lỗi cơ sở dữ liệu", "Internal Server Error", None, str(request.url))
        )
    return build_response(201, "Thêm vị trí đỗ xe thành công", None, new_slot, str(request.url))

@app.get("/parking-slots", response_model=list[ParkingSlotResponse], status_code=status.HTTP_200_OK)
def get_all(request: Request, db: Session = Depends(get_db)):
    slots = get_all_slots(db)
    return build_response(200, "Danh sách vị trí đỗ xe", None, slots, str(request.url))

@app.get("/parking-slots/{slot_id}", response_model=ParkingSlotResponse, status_code=status.HTTP_200_OK)
def get_slot(slot_id: int, request: Request, db: Session = Depends(get_db)):
    slot = get_slot_by_id(slot_id, db)
    if slot is None:
        raise HTTPException(
            status_code=404,
            detail=build_response(404, "Parking slot not found", "Not Found", None, str(request.url))
        )
    return build_response(200, "Chi tiết vị trí đỗ xe", None, slot, str(request.url))