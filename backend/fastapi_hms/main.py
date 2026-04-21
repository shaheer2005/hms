from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes import patients, appointments, doctors, pharmacy, lab, radiology, billing, inventory, emergency, ambulance

app = FastAPI(title="Hospital Management System API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(patients.router, prefix="/api/patients", tags=["patients"])
app.include_router(appointments.router, prefix="/api/appointments", tags=["appointments"])
app.include_router(doctors.router, prefix="/api/doctors", tags=["doctors"])
app.include_router(pharmacy.router, prefix="/api/pharmacy", tags=["pharmacy"])
app.include_router(lab.router, prefix="/api/lab", tags=["lab"])
app.include_router(radiology.router, prefix="/api/radiology", tags=["radiology"])
app.include_router(billing.router, prefix="/api/billing", tags=["billing"])
app.include_router(inventory.router, prefix="/api/inventory", tags=["inventory"])
app.include_router(emergency.router, prefix="/api/emergency", tags=["emergency"])
app.include_router(ambulance.router, prefix="/api/ambulance", tags=["ambulance"])

@app.get("/")
async def root():
    return {"message": "Hospital Management System API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)