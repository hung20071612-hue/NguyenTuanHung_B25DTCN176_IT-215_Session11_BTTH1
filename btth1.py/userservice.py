from sqlalchemy.orm import Session
from models import ParkingSlotModel
from schemas import ParkingSlotCreate

def create_parking_slot(slot: ParkingSlotCreate, db: Session):
    check = db.query(ParkingSlotModel).filter(ParkingSlotModel.slot_code == slot.slot_code).first()
    if check:
        return None
    
    new_slot = ParkingSlotModel(
        slot_code=slot.slot_code,
        zone_name=slot.zone_name,
        max_weight=slot.max_weight
    )
    try:
        db.add(new_slot)
        db.commit()
        db.refresh(new_slot)
        return new_slot
    except Exception:
        db.rollback()
        return False

def get_all_slots(db: Session):
    return db.query(ParkingSlotModel).all()

def get_slot_by_id(slot_id: int, db: Session):
    return db.query(ParkingSlotModel).filter(ParkingSlotModel.id == slot_id).first()