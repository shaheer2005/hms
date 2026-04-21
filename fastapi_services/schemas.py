from pydantic import BaseModel
from typing import Optional
from datetime import date, time, datetime

class RoleBase(BaseModel):
    name: str
    description: Optional[str] = None

class RoleCreate(RoleBase):
    pass

class Role(RoleBase):
    id: int
    class Config:
        from_attributes = True

class UserBase(BaseModel):
    username: str
    email: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    phone: Optional[str] = None
    role_id: Optional[int] = None

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    is_active: bool
    class Config:
        from_attributes = True

class PatientBase(BaseModel):
    first_name: str
    last_name: str
    date_of_birth: Optional[date] = None
    gender: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    emergency_contact_name: Optional[str] = None
    emergency_contact_phone: Optional[str] = None
    blood_group: Optional[str] = None
    allergies: Optional[str] = None
    medical_history: Optional[str] = None

class PatientCreate(PatientBase):
    pass

class Patient(PatientBase):
    id: int
    class Config:
        from_attributes = True

class DoctorBase(BaseModel):
    user_id: int
    specialization: Optional[str] = None
    license_number: Optional[str] = None
    experience_years: Optional[int] = None
    consultation_fee: Optional[float] = 0.0

class DoctorCreate(DoctorBase):
    pass

class Doctor(DoctorBase):
    id: int
    user: Optional[User] = None
    class Config:
        from_attributes = True

class AppointmentBase(BaseModel):
    patient_id: int
    doctor_id: int
    appointment_date: date
    appointment_time: time
    reason: Optional[str] = None
    notes: Optional[str] = None

class AppointmentCreate(AppointmentBase):
    pass

class Appointment(AppointmentBase):
    id: int
    status: str
    class Config:
        from_attributes = True

class AdmissionBase(BaseModel):
    patient_id: int
    doctor_id: int
    admission_date: date
    discharge_date: Optional[date] = None
    room_number: Optional[str] = None
    bed_number: Optional[str] = None
    diagnosis: Optional[str] = None
    treatment_plan: Optional[str] = None
    status: Optional[str] = "active"

class AdmissionCreate(AdmissionBase):
    pass

class Admission(AdmissionBase):
    id: int
    class Config:
        from_attributes = True

class PrescriptionBase(BaseModel):
    patient_id: int
    doctor_id: int
    prescription_date: date

class PrescriptionCreate(PrescriptionBase):
    pass

class Prescription(PrescriptionBase):
    id: int
    class Config:
        from_attributes = True

class BillBase(BaseModel):
    patient_id: int
    bill_date: Optional[date] = None
    total_amount: Optional[float] = 0.0
    paid_amount: Optional[float] = 0.0
    status: Optional[str] = "unpaid"

class BillCreate(BillBase):
    pass

class Bill(BillBase):
    id: int
    class Config:
        from_attributes = True

class MedicineBase(BaseModel):
    name: str
    generic_name: Optional[str] = None
    description: Optional[str] = None
    dosage_form: Optional[str] = None
    strength: Optional[str] = None
    manufacturer: Optional[str] = None
    unit_price: Optional[float] = 0.0
    stock_quantity: Optional[int] = 0
    expiry_date: Optional[date] = None

class MedicineCreate(MedicineBase):
    pass

class Medicine(MedicineBase):
    id: int
    class Config:
        from_attributes = True

class PrescriptionItemBase(BaseModel):
    prescription_id: int
    medicine_id: int
    dosage: Optional[str] = None
    frequency: Optional[str] = None
    duration_days: Optional[int] = None
    quantity: Optional[int] = None
    instructions: Optional[str] = None

class PrescriptionItemCreate(PrescriptionItemBase):
    pass

class PrescriptionItem(PrescriptionItemBase):
    id: int
    class Config:
        from_attributes = True

class LabTestBase(BaseModel):
    name: str
    description: Optional[str] = None
    category: Optional[str] = None
    normal_range: Optional[str] = None
    unit: Optional[str] = None
    price: Optional[float] = 0.0

class LabTestCreate(LabTestBase):
    pass

class LabTest(LabTestBase):
    id: int
    class Config:
        from_attributes = True

class LabOrderBase(BaseModel):
    patient_id: int
    doctor_id: int
    order_date: date
    status: Optional[str] = "ordered"

class LabOrderCreate(LabOrderBase):
    pass

class LabOrder(LabOrderBase):
    id: int
    class Config:
        from_attributes = True

class LabResultBase(BaseModel):
    lab_order_id: int
    lab_test_id: int
    result_value: Optional[str] = None
    result_date: Optional[date] = None
    notes: Optional[str] = None
    is_abnormal: Optional[bool] = False

class LabResultCreate(LabResultBase):
    pass

class LabResult(LabResultBase):
    id: int
    class Config:
        from_attributes = True

class MedicalRecordBase(BaseModel):
    patient_id: int
    doctor_id: int
    visit_date: datetime
    visit_type: Optional[str] = None
    chief_complaint: Optional[str] = None
    diagnosis: Optional[str] = None
    treatment: Optional[str] = None
    prescription_id: Optional[int] = None
    notes: Optional[str] = None
    follow_up_date: Optional[date] = None

class MedicalRecordCreate(MedicalRecordBase):
    pass

class MedicalRecord(MedicalRecordBase):
    id: int
    class Config:
        from_attributes = True

class VitalSignsBase(BaseModel):
    patient_id: int
    recorded_at: datetime
    blood_pressure_systolic: Optional[int] = None
    blood_pressure_diastolic: Optional[int] = None
    heart_rate: Optional[int] = None
    temperature: Optional[float] = None
    respiratory_rate: Optional[int] = None
    oxygen_saturation: Optional[int] = None
    weight: Optional[float] = None
    height: Optional[float] = None
    bmi: Optional[float] = None
    recorded_by: int

class VitalSignsCreate(VitalSignsBase):
    pass

class VitalSigns(VitalSignsBase):
    id: int
    class Config:
        from_attributes = True

class InventoryItemBase(BaseModel):
    name: str
    category: Optional[str] = None
    description: Optional[str] = None
    unit: Optional[str] = None
    current_stock: Optional[int] = 0
    minimum_stock: Optional[int] = 10
    maximum_stock: Optional[int] = 1000
    unit_cost: Optional[float] = 0.0
    supplier: Optional[str] = None
    expiry_date: Optional[date] = None
    location: Optional[str] = None

class InventoryItemCreate(InventoryItemBase):
    pass

class InventoryItem(InventoryItemBase):
    id: int
    class Config:
        from_attributes = True

class RadiologyTestBase(BaseModel):
    name: str
    category: Optional[str] = None
    description: Optional[str] = None
    preparation_instructions: Optional[str] = None
    contraindications: Optional[str] = None
    price: Optional[float] = 0.0
    estimated_duration_minutes: Optional[int] = None
    is_active: Optional[bool] = True

class RadiologyTestCreate(RadiologyTestBase):
    pass

class RadiologyTest(RadiologyTestBase):
    id: int
    class Config:
        from_attributes = True

class RadiologyOrderBase(BaseModel):
    patient_id: int
    doctor_id: int
    radiology_test_id: int
    order_date: datetime
    scheduled_date: Optional[date] = None
    scheduled_time: Optional[time] = None
    priority: Optional[str] = "routine"
    clinical_indication: Optional[str] = None
    status: Optional[str] = "ordered"
    notes: Optional[str] = None

class RadiologyOrderCreate(RadiologyOrderBase):
    pass

class RadiologyOrder(RadiologyOrderBase):
    id: int
    patient: Optional[Patient] = None
    doctor: Optional[Doctor] = None
    radiology_test: Optional[RadiologyTest] = None
    class Config:
        from_attributes = True

class RadiologyResultBase(BaseModel):
    radiology_order_id: int
    radiologist_id: int
    result_date: datetime
    findings: Optional[str] = None
    impression: Optional[str] = None
    recommendations: Optional[str] = None
    image_urls: Optional[str] = None
    report_status: Optional[str] = "preliminary"
    is_abnormal: Optional[bool] = False

class RadiologyResultCreate(RadiologyResultBase):
    pass

class RadiologyResult(RadiologyResultBase):
    id: int
    radiology_order: Optional[RadiologyOrder] = None
    class Config:
        from_attributes = True

class EmergencyCaseBase(BaseModel):
    patient_id: int
    triage_level: Optional[str] = None
    arrival_time: datetime
    chief_complaint: Optional[str] = None
    vital_signs_on_arrival: Optional[str] = None
    initial_assessment: Optional[str] = None
    treatment_given: Optional[str] = None
    disposition: Optional[str] = None
    disposition_time: Optional[datetime] = None
    assigned_doctor_id: Optional[int] = None
    assigned_nurse_id: Optional[int] = None
    status: Optional[str] = "active"

class EmergencyCaseCreate(EmergencyCaseBase):
    pass

class EmergencyCase(EmergencyCaseBase):
    id: int
    patient: Optional[Patient] = None
    assigned_doctor: Optional[Doctor] = None
    assigned_nurse: Optional[User] = None
    class Config:
        from_attributes = True

class AmbulanceBase(BaseModel):
    vehicle_number: str
    license_plate: Optional[str] = None
    type: Optional[str] = None
    status: Optional[str] = "available"
    current_location: Optional[str] = None
    contact_number: Optional[str] = None
    equipment: Optional[str] = None
    notes: Optional[str] = None
    driver_id: Optional[int] = None
    base_location: Optional[str] = None

class AmbulanceCreate(AmbulanceBase):
    pass

class Ambulance(AmbulanceBase):
    id: int
    class Config:
        from_attributes = True

class AmbulanceRequestBase(BaseModel):
    patient_id: Optional[int] = None
    patient_name: Optional[str] = None
    patient_phone: Optional[str] = None
    pickup_location: Optional[str] = None
    destination: Optional[str] = None
    request_time: datetime
    priority: Optional[str] = "routine"
    request_type: Optional[str] = None
    medical_condition: Optional[str] = None
    special_requirements: Optional[str] = None
    requested_by: Optional[str] = None
    ambulance_id: Optional[int] = None
    driver_id: Optional[int] = None
    status: Optional[str] = "requested"
    pickup_time: Optional[datetime] = None
    completion_time: Optional[datetime] = None
    notes: Optional[str] = None

class AmbulanceRequestCreate(AmbulanceRequestBase):
    pass

class AmbulanceRequest(AmbulanceRequestBase):
    id: int
    patient: Optional[Patient] = None
    ambulance: Optional[Ambulance] = None
    driver: Optional[User] = None
    class Config:
        from_attributes = True

