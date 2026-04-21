from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import engine, get_db
from models import Base, Role, User as UserModel, Patient as PatientModel, Doctor as DoctorModel, Appointment as AppointmentModel, Admission as AdmissionModel, Prescription as PrescriptionModel, Bill as BillModel, Medicine as MedicineModel, PrescriptionItem as PrescriptionItemModel, LabTest as LabTestModel, LabOrder as LabOrderModel, LabResult as LabResultModel, MedicalRecord as MedicalRecordModel, VitalSigns as VitalSignsModel, InventoryItem as InventoryItemModel, RadiologyTest as RadiologyTestModel, RadiologyOrder as RadiologyOrderModel, RadiologyResult as RadiologyResultModel, EmergencyCase as EmergencyCaseModel, Ambulance as AmbulanceModel, AmbulanceRequest as AmbulanceRequestModel
from schemas import UserCreate, User as UserSchema, PatientCreate, Patient as PatientSchema, DoctorCreate, Doctor as DoctorSchema, AppointmentCreate, Appointment as AppointmentSchema, AdmissionCreate, Admission as AdmissionSchema, PrescriptionCreate, Prescription as PrescriptionSchema, BillCreate, Bill as BillSchema, MedicineCreate, Medicine as MedicineSchema, PrescriptionItemCreate, PrescriptionItem as PrescriptionItemSchema, LabTestCreate, LabTest as LabTestSchema, LabOrderCreate, LabOrder as LabOrderSchema, LabResultCreate, LabResult as LabResultSchema, MedicalRecordCreate, MedicalRecord as MedicalRecordSchema, VitalSignsCreate, VitalSigns as VitalSignsSchema, InventoryItemCreate, InventoryItem as InventoryItemSchema, RadiologyTestCreate, RadiologyTest as RadiologyTestSchema, RadiologyOrderCreate, RadiologyOrder as RadiologyOrderSchema, RadiologyResultCreate, RadiologyResult as RadiologyResultSchema, EmergencyCaseCreate, EmergencyCase as EmergencyCaseSchema, AmbulanceCreate, Ambulance as AmbulanceSchema, AmbulanceRequestCreate, AmbulanceRequest as AmbulanceRequestSchema
from auth import get_current_user, create_access_token, get_password_hash, verify_password
from datetime import timedelta

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Hospital Management System API")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/register", response_model=UserSchema)
def register_user(user: dict, db: Session = Depends(get_db)):
    # Check if user already exists
    db_user = db.query(UserModel).filter(UserModel.username == user["username"]).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    
    # Get role by name
    role_name = user.get("role_name", "patient")
    role = db.query(Role).filter(Role.name == role_name).first()
    if not role:
        # Create role if it doesn't exist
        role = Role(name=role_name, description=f"{role_name.capitalize()} role")
        db.add(role)
        db.commit()
        db.refresh(role)
    
    # Create user
    hashed_password = get_password_hash(user["password"])
    db_user = UserModel(
        username=user["username"],
        email=user["email"],
        password_hash=hashed_password,
        first_name=user.get("first_name"),
        last_name=user.get("last_name"),
        phone=user.get("phone"),
        role_id=role.id
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@app.post("/token")
def login(user_credentials: dict, db: Session = Depends(get_db)):
    user = db.query(UserModel).filter(UserModel.username == user_credentials["username"]).first()
    if not user or not verify_password(user_credentials["password"], user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    access_token = create_access_token(data={"sub": user.username}, expires_delta=timedelta(minutes=30))

    # Get role information
    role = db.query(Role).filter(Role.id == user.role_id).first()
    role_name = role.name if role else "patient"

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "role": role_name,
        "user_id": user.id
    }

@app.get("/users", response_model=list[UserSchema])
def get_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    users = db.query(UserModel).offset(skip).limit(limit).all()
    return users

@app.get("/patients", response_model=list[PatientSchema])
def get_patients(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    patients = db.query(PatientModel).offset(skip).limit(limit).all()
    return patients

@app.post("/patients", response_model=PatientSchema)
def create_patient(patient: PatientCreate, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    db_patient = PatientModel(**patient.dict())
    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)
    return db_patient

@app.get("/doctors", response_model=list[DoctorSchema])
def get_doctors(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    doctors = db.query(DoctorModel).offset(skip).limit(limit).all()
    return doctors

@app.post("/doctors", response_model=DoctorSchema)
def create_doctor(doctor: DoctorCreate, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    db_doctor = DoctorModel(**doctor.dict())
    db.add(db_doctor)
    db.commit()
    db.refresh(db_doctor)
    return db_doctor

@app.get("/appointments", response_model=list[AppointmentSchema])
def get_appointments(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    appointments = db.query(AppointmentModel).offset(skip).limit(limit).all()
    return appointments

@app.post("/appointments", response_model=AppointmentSchema)
def create_appointment(appointment: AppointmentCreate, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    db_appointment = AppointmentModel(**appointment.dict())
    db.add(db_appointment)
    db.commit()
    db.refresh(db_appointment)
    return db_appointment

@app.get("/admissions", response_model=list[AdmissionSchema])
def get_admissions(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    admissions = db.query(AdmissionModel).offset(skip).limit(limit).all()
    return admissions

@app.post("/admissions", response_model=AdmissionSchema)
def create_admission(admission: AdmissionCreate, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    db_admission = AdmissionModel(**admission.dict())
    db.add(db_admission)
    db.commit()
    db.refresh(db_admission)
    return db_admission

@app.get("/prescriptions", response_model=list[PrescriptionSchema])
def get_prescriptions(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    prescriptions = db.query(PrescriptionModel).offset(skip).limit(limit).all()
    return prescriptions

@app.post("/prescriptions", response_model=PrescriptionSchema)
def create_prescription(prescription: PrescriptionCreate, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    db_prescription = PrescriptionModel(**prescription.dict())
    db.add(db_prescription)
    db.commit()
    db.refresh(db_prescription)
    return db_prescription

@app.get("/bills", response_model=list[BillSchema])
def get_bills(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    bills = db.query(BillModel).offset(skip).limit(limit).all()
    return bills

@app.post("/bills", response_model=BillSchema)
def create_bill(bill: BillCreate, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    db_bill = BillModel(**bill.dict())
    db.add(db_bill)
    db.commit()
    db.refresh(db_bill)
    return db_bill

@app.get("/medicines", response_model=list[MedicineSchema])
def get_medicines(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    medicines = db.query(MedicineModel).offset(skip).limit(limit).all()
    return medicines

@app.post("/medicines", response_model=MedicineSchema)
def create_medicine(medicine: MedicineCreate, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    db_medicine = MedicineModel(**medicine.dict())
    db.add(db_medicine)
    db.commit()
    db.refresh(db_medicine)
    return db_medicine

@app.get("/prescription-items", response_model=list[PrescriptionItemSchema])
def get_prescription_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    items = db.query(PrescriptionItemModel).offset(skip).limit(limit).all()
    return items

@app.post("/prescription-items", response_model=PrescriptionItemSchema)
def create_prescription_item(item: PrescriptionItemCreate, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    db_item = PrescriptionItemModel(**item.dict())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

@app.get("/lab-tests", response_model=list[LabTestSchema])
def get_lab_tests(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    lab_tests = db.query(LabTestModel).offset(skip).limit(limit).all()
    return lab_tests

@app.post("/lab-tests", response_model=LabTestSchema)
def create_lab_test(lab_test: LabTestCreate, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    db_lab_test = LabTestModel(**lab_test.dict())
    db.add(db_lab_test)
    db.commit()
    db.refresh(db_lab_test)
    return db_lab_test

@app.get("/lab-orders", response_model=list[LabOrderSchema])
def get_lab_orders(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    lab_orders = db.query(LabOrderModel).offset(skip).limit(limit).all()
    return lab_orders

@app.post("/lab-orders", response_model=LabOrderSchema)
def create_lab_order(lab_order: LabOrderCreate, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    db_lab_order = LabOrderModel(**lab_order.dict())
    db.add(db_lab_order)
    db.commit()
    db.refresh(db_lab_order)
    return db_lab_order

@app.get("/lab-results", response_model=list[LabResultSchema])
def get_lab_results(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    lab_results = db.query(LabResultModel).offset(skip).limit(limit).all()
    return lab_results

@app.post("/lab-results", response_model=LabResultSchema)
def create_lab_result(lab_result: LabResultCreate, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    db_lab_result = LabResultModel(**lab_result.dict())
    db.add(db_lab_result)
    db.commit()
    db.refresh(db_lab_result)
    return db_lab_result

# Medical Records API
@app.get("/medical-records", response_model=list[MedicalRecordSchema])
def get_medical_records(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    medical_records = db.query(MedicalRecordModel).offset(skip).limit(limit).all()
    return medical_records

@app.post("/medical-records", response_model=MedicalRecordSchema)
def create_medical_record(medical_record: MedicalRecordCreate, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    db_medical_record = MedicalRecordModel(**medical_record.dict())
    db.add(db_medical_record)
    db.commit()
    db.refresh(db_medical_record)
    return db_medical_record

@app.get("/medical-records/{patient_id}", response_model=list[MedicalRecordSchema])
def get_patient_medical_records(patient_id: int, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    medical_records = db.query(MedicalRecordModel).filter(MedicalRecordModel.patient_id == patient_id).all()
    return medical_records

# Vital Signs API
@app.get("/vital-signs", response_model=list[VitalSignsSchema])
def get_vital_signs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    vital_signs = db.query(VitalSignsModel).offset(skip).limit(limit).all()
    return vital_signs

@app.post("/vital-signs", response_model=VitalSignsSchema)
def create_vital_signs(vital_signs: VitalSignsCreate, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    db_vital_signs = VitalSignsModel(**vital_signs.dict())
    db.add(db_vital_signs)
    db.commit()
    db.refresh(db_vital_signs)
    return db_vital_signs

@app.get("/vital-signs/{patient_id}", response_model=list[VitalSignsSchema])
def get_patient_vital_signs(patient_id: int, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    vital_signs = db.query(VitalSignsModel).filter(VitalSignsModel.patient_id == patient_id).order_by(VitalSignsModel.recorded_at.desc()).all()
    return vital_signs

# Inventory API
@app.get("/inventory", response_model=list[InventoryItemSchema])
def get_inventory(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    inventory = db.query(InventoryItemModel).offset(skip).limit(limit).all()
    return inventory

@app.post("/inventory", response_model=InventoryItemSchema)
def create_inventory_item(inventory_item: InventoryItemCreate, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    db_inventory_item = InventoryItemModel(**inventory_item.dict())
    db.add(db_inventory_item)
    db.commit()
    db.refresh(db_inventory_item)
    return db_inventory_item

@app.get("/inventory/low-stock", response_model=list[InventoryItemSchema])
def get_low_stock_inventory(db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    low_stock_items = db.query(InventoryItemModel).filter(InventoryItemModel.current_stock <= InventoryItemModel.minimum_stock).all()
    return low_stock_items

# Radiology API
@app.get("/radiology-tests", response_model=list[RadiologyTestSchema])
def get_radiology_tests(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    radiology_tests = db.query(RadiologyTestModel).filter(RadiologyTestModel.is_active == True).offset(skip).limit(limit).all()
    return radiology_tests

@app.post("/radiology-tests", response_model=RadiologyTestSchema)
def create_radiology_test(radiology_test: RadiologyTestCreate, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    db_radiology_test = RadiologyTestModel(**radiology_test.dict())
    db.add(db_radiology_test)
    db.commit()
    db.refresh(db_radiology_test)
    return db_radiology_test

@app.get("/radiology-orders", response_model=list[RadiologyOrderSchema])
def get_radiology_orders(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    radiology_orders = db.query(RadiologyOrderModel).offset(skip).limit(limit).all()
    return radiology_orders

@app.post("/radiology-orders", response_model=RadiologyOrderSchema)
def create_radiology_order(radiology_order: RadiologyOrderCreate, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    db_radiology_order = RadiologyOrderModel(**radiology_order.dict())
    db.add(db_radiology_order)
    db.commit()
    db.refresh(db_radiology_order)
    return db_radiology_order

@app.get("/radiology-orders/{patient_id}", response_model=list[RadiologyOrderSchema])
def get_patient_radiology_orders(patient_id: int, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    radiology_orders = db.query(RadiologyOrderModel).filter(RadiologyOrderModel.patient_id == patient_id).all()
    return radiology_orders

@app.get("/radiology-results", response_model=list[RadiologyResultSchema])
def get_radiology_results(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    radiology_results = db.query(RadiologyResultModel).offset(skip).limit(limit).all()
    return radiology_results

@app.post("/radiology-results", response_model=RadiologyResultSchema)
def create_radiology_result(radiology_result: RadiologyResultCreate, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    db_radiology_result = RadiologyResultModel(**radiology_result.dict())
    db.add(db_radiology_result)
    db.commit()
    db.refresh(db_radiology_result)
    return db_radiology_result

# Emergency API
@app.get("/emergency-cases", response_model=list[EmergencyCaseSchema])
def get_emergency_cases(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    emergency_cases = db.query(EmergencyCaseModel).offset(skip).limit(limit).all()
    return emergency_cases

@app.post("/emergency-cases", response_model=EmergencyCaseSchema)
def create_emergency_case(emergency_case: EmergencyCaseCreate, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    db_emergency_case = EmergencyCaseModel(**emergency_case.dict())
    db.add(db_emergency_case)
    db.commit()
    db.refresh(db_emergency_case)
    return db_emergency_case

@app.get("/emergency-cases/active", response_model=list[EmergencyCaseSchema])
def get_active_emergency_cases(db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    active_cases = db.query(EmergencyCaseModel).filter(EmergencyCaseModel.status == "active").all()
    return active_cases

# Ambulance API
@app.get("/ambulances", response_model=list[AmbulanceSchema])
def get_ambulances(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    ambulances = db.query(AmbulanceModel).offset(skip).limit(limit).all()
    return ambulances

@app.post("/ambulances", response_model=AmbulanceSchema)
def create_ambulance(ambulance: AmbulanceCreate, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    db_ambulance = AmbulanceModel(**ambulance.dict())
    db.add(db_ambulance)
    db.commit()
    db.refresh(db_ambulance)
    return db_ambulance

@app.get("/ambulance-requests", response_model=list[AmbulanceRequestSchema])
def get_ambulance_requests(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    ambulance_requests = db.query(AmbulanceRequestModel).offset(skip).limit(limit).all()
    return ambulance_requests

@app.post("/ambulance-requests", response_model=AmbulanceRequestSchema)
def create_ambulance_request(ambulance_request: AmbulanceRequestCreate, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    db_ambulance_request = AmbulanceRequestModel(**ambulance_request.dict())
    db.add(db_ambulance_request)
    db.commit()
    db.refresh(db_ambulance_request)
    return db_ambulance_request

@app.get("/ambulances/available", response_model=list[AmbulanceSchema])
def get_available_ambulances(db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    available_ambulances = db.query(AmbulanceModel).filter(AmbulanceModel.status == "available").all()
    return available_ambulances

@app.get("/ambulances/{ambulance_id}", response_model=AmbulanceSchema)
def get_ambulance(ambulance_id: int, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    ambulance = db.query(AmbulanceModel).filter(AmbulanceModel.id == ambulance_id).first()
    if not ambulance:
        raise HTTPException(status_code=404, detail="Ambulance not found")
    return ambulance

@app.put("/ambulances/{ambulance_id}", response_model=AmbulanceSchema)
def update_ambulance(ambulance_id: int, ambulance_updates: dict, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    ambulance = db.query(AmbulanceModel).filter(AmbulanceModel.id == ambulance_id).first()
    if not ambulance:
        raise HTTPException(status_code=404, detail="Ambulance not found")
    for key, value in ambulance_updates.items():
        if hasattr(ambulance, key):
            setattr(ambulance, key, value)
    db.commit()
    db.refresh(ambulance)
    return ambulance

@app.get("/ambulance-requests/{request_id}", response_model=AmbulanceRequestSchema)
def get_ambulance_request(request_id: int, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    request = db.query(AmbulanceRequestModel).filter(AmbulanceRequestModel.id == request_id).first()
    if not request:
        raise HTTPException(status_code=404, detail="Ambulance request not found")
    return request

@app.put("/ambulance-requests/{request_id}", response_model=AmbulanceRequestSchema)
def update_ambulance_request(request_id: int, request_updates: dict, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    request = db.query(AmbulanceRequestModel).filter(AmbulanceRequestModel.id == request_id).first()
    if not request:
        raise HTTPException(status_code=404, detail="Ambulance request not found")
    for key, value in request_updates.items():
        if hasattr(request, key):
            setattr(request, key, value)
    if request_updates.get("status") == "assigned" and request.ambulance_id:
        ambulance = db.query(AmbulanceModel).filter(AmbulanceModel.id == request.ambulance_id).first()
        if ambulance:
            ambulance.status = "on_call"
            db.add(ambulance)
    db.commit()
    db.refresh(request)
    return request

@app.get("/emergency-cases/{case_id}", response_model=EmergencyCaseSchema)
def get_emergency_case(case_id: int, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    case = db.query(EmergencyCaseModel).filter(EmergencyCaseModel.id == case_id).first()
    if not case:
        raise HTTPException(status_code=404, detail="Emergency case not found")
    return case

@app.put("/emergency-cases/{case_id}", response_model=EmergencyCaseSchema)
def update_emergency_case(case_id: int, case_updates: dict, db: Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    case = db.query(EmergencyCaseModel).filter(EmergencyCaseModel.id == case_id).first()
    if not case:
        raise HTTPException(status_code=404, detail="Emergency case not found")
    for key, value in case_updates.items():
        if hasattr(case, key):
            setattr(case, key, value)
    db.commit()
    db.refresh(case)
    return case

# Add more routes for other modules