from sqlalchemy import Column, Integer, String, Date, Time, Text, Boolean, DECIMAL, TIMESTAMP, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Role(Base):
    __tablename__ = "roles"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, nullable=False)
    description = Column(Text)

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    first_name = Column(String(50))
    last_name = Column(String(50))
    phone = Column(String(20))
    role_id = Column(Integer, ForeignKey("roles.id"))
    is_active = Column(Boolean, default=True)

class Patient(Base):
    __tablename__ = "patients"
    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    date_of_birth = Column(Date)
    gender = Column(String(10))
    phone = Column(String(20))
    email = Column(String(100))
    address = Column(Text)
    emergency_contact_name = Column(String(100))
    emergency_contact_phone = Column(String(20))
    blood_group = Column(String(5))
    allergies = Column(Text)
    medical_history = Column(Text)

class Doctor(Base):
    __tablename__ = "doctors"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    specialization = Column(String(100))
    license_number = Column(String(50), unique=True)
    experience_years = Column(Integer)
    consultation_fee = Column(DECIMAL(10,2))

    user = relationship("User", backref="doctor_profile")

class Appointment(Base):
    __tablename__ = "appointments"
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"))
    doctor_id = Column(Integer, ForeignKey("doctors.id"))
    appointment_date = Column(Date, nullable=False)
    appointment_time = Column(Time, nullable=False)
    status = Column(String(20), default="scheduled")
    reason = Column(Text)
    notes = Column(Text)

class Admission(Base):
    __tablename__ = "admissions"
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"))
    doctor_id = Column(Integer, ForeignKey("doctors.id"))
    admission_date = Column(Date, nullable=False)
    discharge_date = Column(Date)
    room_number = Column(String(20))
    bed_number = Column(String(20))
    diagnosis = Column(Text)
    treatment_plan = Column(Text)
    status = Column(String(20), default="active")

class Prescription(Base):
    __tablename__ = "prescriptions"
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"))
    doctor_id = Column(Integer, ForeignKey("doctors.id"))
    prescription_date = Column(Date)

class Bill(Base):
    __tablename__ = "bills"
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"))
    bill_date = Column(Date)
    total_amount = Column(DECIMAL(10,2), default=0)
    paid_amount = Column(DECIMAL(10,2), default=0)
    status = Column(String(20), default="unpaid")

class Medicine(Base):
    __tablename__ = "medicines"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    generic_name = Column(String(100))
    description = Column(Text)
    dosage_form = Column(String(50))  # tablet, capsule, syrup, etc.
    strength = Column(String(50))  # e.g., 500mg
    manufacturer = Column(String(100))
    unit_price = Column(DECIMAL(10,2))
    stock_quantity = Column(Integer, default=0)
    expiry_date = Column(Date)

class PrescriptionItem(Base):
    __tablename__ = "prescription_items"
    id = Column(Integer, primary_key=True, index=True)
    prescription_id = Column(Integer, ForeignKey("prescriptions.id"))
    medicine_id = Column(Integer, ForeignKey("medicines.id"))
    dosage = Column(String(100))
    frequency = Column(String(100))
    duration_days = Column(Integer)
    quantity = Column(Integer)
    instructions = Column(Text)

class LabTest(Base):
    __tablename__ = "lab_tests"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    category = Column(String(50))  # blood, urine, imaging, etc.
    normal_range = Column(String(100))
    unit = Column(String(20))
    price = Column(DECIMAL(10,2))

class LabOrder(Base):
    __tablename__ = "lab_orders"
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"))
    doctor_id = Column(Integer, ForeignKey("doctors.id"))
    order_date = Column(Date, nullable=False)
    status = Column(String(20), default="ordered")  # ordered, completed, cancelled

class LabResult(Base):
    __tablename__ = "lab_results"
    id = Column(Integer, primary_key=True, index=True)
    lab_order_id = Column(Integer, ForeignKey("lab_orders.id"))
    lab_test_id = Column(Integer, ForeignKey("lab_tests.id"))
    result_value = Column(String(100))
    result_date = Column(Date)
    notes = Column(Text)
    is_abnormal = Column(Boolean, default=False)

class MedicalRecord(Base):
    __tablename__ = "medical_records"
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"))
    doctor_id = Column(Integer, ForeignKey("doctors.id"))
    visit_date = Column(TIMESTAMP, nullable=False)
    visit_type = Column(String(50))  # consultation, follow-up, emergency, etc.
    chief_complaint = Column(Text)
    diagnosis = Column(Text)
    treatment = Column(Text)
    prescription_id = Column(Integer, ForeignKey("prescriptions.id"))
    notes = Column(Text)
    follow_up_date = Column(Date)

class VitalSigns(Base):
    __tablename__ = "vital_signs"
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"))
    recorded_at = Column(TIMESTAMP, nullable=False)
    blood_pressure_systolic = Column(Integer)
    blood_pressure_diastolic = Column(Integer)
    heart_rate = Column(Integer)
    temperature = Column(DECIMAL(4,1))
    respiratory_rate = Column(Integer)
    oxygen_saturation = Column(Integer)
    weight = Column(DECIMAL(5,2))
    height = Column(DECIMAL(5,2))
    bmi = Column(DECIMAL(4,1))
    recorded_by = Column(Integer, ForeignKey("users.id"))  # nurse/doctor who recorded

class InventoryItem(Base):
    __tablename__ = "inventory_items"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    category = Column(String(50))  # medicine, equipment, supplies
    description = Column(Text)
    unit = Column(String(20))  # tablets, bottles, pieces, etc.
    current_stock = Column(Integer, default=0)
    minimum_stock = Column(Integer, default=10)
    maximum_stock = Column(Integer, default=1000)
    unit_cost = Column(DECIMAL(10,2))
    supplier = Column(String(100))
    expiry_date = Column(Date)
    location = Column(String(50))  # storage location

class RadiologyTest(Base):
    __tablename__ = "radiology_tests"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)  # X-Ray Chest, MRI Brain, CT Scan, etc.
    category = Column(String(50))  # xray, mri, ct, ultrasound, mammogram
    description = Column(Text)
    preparation_instructions = Column(Text)
    contraindications = Column(Text)
    price = Column(DECIMAL(10,2))
    estimated_duration_minutes = Column(Integer)
    is_active = Column(Boolean, default=True)

class RadiologyOrder(Base):
    __tablename__ = "radiology_orders"
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"))
    doctor_id = Column(Integer, ForeignKey("doctors.id"))
    radiology_test_id = Column(Integer, ForeignKey("radiology_tests.id"))
    order_date = Column(TIMESTAMP, nullable=False)
    scheduled_date = Column(Date)
    scheduled_time = Column(Time)
    priority = Column(String(20), default="routine")  # routine, urgent, emergency
    clinical_indication = Column(Text)
    status = Column(String(20), default="ordered")  # ordered, scheduled, in_progress, completed, cancelled
    notes = Column(Text)

    patient = relationship("Patient")
    doctor = relationship("Doctor")
    radiology_test = relationship("RadiologyTest")

class RadiologyResult(Base):
    __tablename__ = "radiology_results"
    id = Column(Integer, primary_key=True, index=True)
    radiology_order_id = Column(Integer, ForeignKey("radiology_orders.id"))
    radiologist_id = Column(Integer, ForeignKey("doctors.id"))  # doctor who interpreted
    result_date = Column(TIMESTAMP, nullable=False)
    findings = Column(Text)
    impression = Column(Text)
    recommendations = Column(Text)
    image_urls = Column(Text)  # comma-separated URLs to images
    report_status = Column(String(20), default="preliminary")  # preliminary, final
    is_abnormal = Column(Boolean, default=False)

    radiology_order = relationship("RadiologyOrder")

class EmergencyCase(Base):
    __tablename__ = "emergency_cases"
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"))
    triage_level = Column(String(20))  # level_1 (resuscitation), level_2 (emergent), level_3 (urgent), level_4 (less_urgent), level_5 (non_urgent)
    arrival_time = Column(TIMESTAMP, nullable=False)
    chief_complaint = Column(Text)
    vital_signs_on_arrival = Column(Text)  # JSON string with initial vitals
    initial_assessment = Column(Text)
    treatment_given = Column(Text)
    disposition = Column(String(50))  # admitted, discharged, transferred, deceased
    disposition_time = Column(TIMESTAMP)
    assigned_doctor_id = Column(Integer, ForeignKey("doctors.id"))
    assigned_nurse_id = Column(Integer, ForeignKey("users.id"))
    status = Column(String(20), default="active")  # active, completed, transferred

    patient = relationship("Patient")
    assigned_doctor = relationship("Doctor", foreign_keys=[assigned_doctor_id])
    assigned_nurse = relationship("User", foreign_keys=[assigned_nurse_id])

class Ambulance(Base):
    __tablename__ = "ambulances"
    id = Column(Integer, primary_key=True, index=True)
    vehicle_number = Column(String(20), unique=True, nullable=False)
    license_plate = Column(String(20), unique=True)
    type = Column("vehicle_type", String(50))  # basic_life_support, advanced_life_support
    status = Column(String(20), default="available")  # available, on_call, maintenance, out_of_service
    current_location = Column(String(100))
    contact_number = Column(String(20))
    equipment = Column(Text)
    notes = Column(Text)
    driver_id = Column(Integer, ForeignKey("users.id"))
    base_location = Column(String(100))

class AmbulanceRequest(Base):
    __tablename__ = "ambulance_requests"
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"))
    patient_name = Column(String(100))
    patient_phone = Column(String(20))
    pickup_location = Column(Text)
    destination = Column(Text)
    request_time = Column(TIMESTAMP, nullable=False)
    priority = Column(String(20), default="routine")  # routine, urgent, emergency
    request_type = Column(String(50))
    medical_condition = Column(Text)
    special_requirements = Column(Text)
    requested_by = Column(String(100))
    ambulance_id = Column(Integer, ForeignKey("ambulances.id"))
    driver_id = Column(Integer, ForeignKey("users.id"))
    status = Column(String(20), default="requested")  # requested, assigned, en_route, completed, cancelled
    pickup_time = Column(TIMESTAMP)
    completion_time = Column(TIMESTAMP)
    notes = Column(Text)

    patient = relationship("Patient")
    ambulance = relationship("Ambulance")
    driver = relationship("User")

