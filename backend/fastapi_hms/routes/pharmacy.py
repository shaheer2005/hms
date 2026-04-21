from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import PharmacyItem as PharmacyItemModel, Prescription as PrescriptionModel
from ..schemas import PharmacyItem, PharmacyItemCreate, Prescription, PrescriptionCreate

router = APIRouter()

@router.get("/items", response_model=list[PharmacyItem])
async def get_pharmacy_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    items = db.query(PharmacyItemModel).offset(skip).limit(limit).all()
    return items

@router.post("/items", response_model=PharmacyItem)
async def create_pharmacy_item(item: PharmacyItemCreate, db: Session = Depends(get_db)):
    db_item = PharmacyItemModel(**item.dict())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

@router.get("/prescriptions", response_model=list[Prescription])
async def get_prescriptions(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    prescriptions = db.query(PrescriptionModel).offset(skip).limit(limit).all()
    return prescriptions

@router.post("/prescriptions", response_model=Prescription)
async def create_prescription(prescription: PrescriptionCreate, db: Session = Depends(get_db)):
    db_prescription = PrescriptionModel(**prescription.dict())
    db.add(db_prescription)
    db.commit()
    db.refresh(db_prescription)
    return db_prescription