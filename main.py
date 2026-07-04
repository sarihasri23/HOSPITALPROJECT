from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# 👨‍⚕️ STAFF DATA (4 PEOPLE)
# =========================
hospital_workers = [
    {
        "name": "Dr. Smith",
        "specialist": "Heart Doctor",
        "phone": "9876543210",
        "shift_start": "09:00",
        "shift_end": "17:00"
    },
    {
        "name": "Nurse Joy",
        "specialist": "ICU Nurse",
        "phone": "9123456780",
        "shift_start": "08:00",
        "shift_end": "16:00"
    },
    {
        "name": "Dr. Arun",
        "specialist": "Neurologist",
        "phone": "9988776655",
        "shift_start": "10:00",
        "shift_end": "18:00"
    },
    {
        "name": "Dr. Priya",
        "specialist": "Pediatrician",
        "phone": "8877665544",
        "shift_start": "09:30",
        "shift_end": "17:30"
    }
]

# =========================
# 📅 WEEKLY SCHEDULE (ALL 4 STAFF)
# =========================
weekly_schedule = [
    {"name": "Dr. Smith", "date": "2026-05-20", "day": "Monday"},
    {"name": "Nurse Joy", "date": "2026-05-20", "day": "Monday"},
    {"name": "Dr. Arun", "date": "2026-05-21", "day": "Tuesday"},
    {"name": "Dr. Priya", "date": "2026-05-22", "day": "Wednesday"}
]

# =========================
# GET ALL STAFF
# =========================
@app.get("/workers")
def get_workers():
    return hospital_workers

# =========================
# GET WEEKLY SCHEDULE
# =========================
@app.get("/schedule")
def get_schedule():
    return weekly_schedule

# =========================
# CLICK NAME → FULL DETAILS
# =========================
@app.get("/worker/{name}")
def get_worker(name: str):
    for w in hospital_workers:
        if w["name"] == name:
            return w
    return {"error": "Not found"}