from pydantic import BaseModel
from typing import Optional, List
from datetime import date, time, datetime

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
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class AppointmentBase(BaseModel):
    patient_id: int
    doctor_id: int
    appointment_date: date
    appointment_time: time
    status: Optional[str] = "scheduled"
    reason: Optional[str] = None
    notes: Optional[str] = None

class AppointmentCreate(AppointmentBase):
    pass

class Appointment(AppointmentBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class DoctorBase(BaseModel):
    user_id: int
    specialization: Optional[str] = None
    license_number: Optional[str] = None
    experience_years: Optional[int] = None
    consultation_fee: Optional[float] = None
    availability_schedule: Optional[dict] = None

class DoctorCreate(DoctorBase):
    pass

class Doctor(DoctorBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class PharmacyItemBase(BaseModel):
    name: str
    generic_name: Optional[str] = None
    category: Optional[str] = None
    dosage_form: Optional[str] = None
    strength: Optional[str] = None
    manufacturer: Optional[str] = None
    batch_number: Optional[str] = None
    expiry_date: Optional[date] = None
    quantity_in_stock: Optional[int] = 0
    unit_price: Optional[float] = None
    selling_price: Optional[float] = None

class PharmacyItemCreate(PharmacyItemBase):
    pass

class PharmacyItem(PharmacyItemBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class PrescriptionBase(BaseModel):
    patient_id: int
    doctor_id: int
    appointment_id: Optional[int] = None
    admission_id: Optional[int] = None
    prescription_date: Optional[date] = None
    notes: Optional[str] = None

class PrescriptionCreate(PrescriptionBase):
    pass

class Prescription(PrescriptionBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

class LabTestOrderBase(BaseModel):
    patient_id: int
    doctor_id: int
    appointment_id: Optional[int] = None
    admission_id: Optional[int] = None
    order_date: Optional[date] = None
    status: Optional[str] = "ordered"
    total_amount: Optional[float] = None

class LabTestOrderCreate(LabTestOrderBase):
    pass

class LabTestOrder(LabTestOrderBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class RadiologyOrderBase(BaseModel):
    patient_id: int
    doctor_id: int
    appointment_id: Optional[int] = None
    admission_id: Optional[int] = None
    order_date: Optional[date] = None
    status: Optional[str] = "ordered"
    total_amount: Optional[float] = None

class RadiologyOrderCreate(RadiologyOrderBase):
    pass

class RadiologyOrder(RadiologyOrderBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class BillBase(BaseModel):
    patient_id: int
    bill_date: Optional[date] = None
    due_date: Optional[date] = None
    total_amount: Optional[float] = 0
    paid_amount: Optional[float] = 0
    status: Optional[str] = "unpaid"

class BillCreate(BillBase):
    pass

class Bill(BillBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class EmergencyCaseBase(BaseModel):
    patient_id: int
    reported_by: Optional[int] = None
    incident_date: Optional[datetime] = None
    severity: Optional[str] = "medium"
    description: Optional[str] = None
    status: Optional[str] = "active"
    triage_notes: Optional[str] = None

class EmergencyCaseCreate(EmergencyCaseBase):
    pass

class EmergencyCase(EmergencyCaseBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class AmbulanceRequestBase(BaseModel):
    patient_id: int
    requested_by: Optional[int] = None
    request_date: Optional[datetime] = None
    pickup_location: Optional[str] = None
    destination: Optional[str] = None
    urgency: Optional[str] = "urgent"
    status: Optional[str] = "requested"
    ambulance_id: Optional[str] = None
    driver_name: Optional[str] = None
    notes: Optional[str] = None

class AmbulanceRequestCreate(AmbulanceRequestBase):
    pass

class AmbulanceRequest(AmbulanceRequestBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True