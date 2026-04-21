from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import LabTestOrder as LabTestOrderModel
from ..schemas import LabTestOrder, LabTestOrderCreate

router = APIRouter()

@router.get("/orders", response_model=list[LabTestOrder])
async def get_lab_orders(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    orders = db.query(LabTestOrderModel).offset(skip).limit(limit).all()
    return orders

@router.post("/orders", response_model=LabTestOrder)
async def create_lab_order(order: LabTestOrderCreate, db: Session = Depends(get_db)):
    db_order = LabTestOrderModel(**order.dict())
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order