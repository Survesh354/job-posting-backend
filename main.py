from fastapi import FastAPI, UploadFile, File
from database import db
from models import User, Job
from auth import hash_password, verify_password
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# ✅ CORS (important for React)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # allow all (for development)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ HOME ROUTE (FIXED)
@app.get("/")
def home():
    return {"message": "Backend is running 🚀"}

# ---------------- AUTH ----------------

@app.post("/register")
def register(user: User):
    user.password = hash_password(user.password)
    db.users.insert_one(user.dict())
    return {"message": "User registered"}

@app.post("/login")
def login(data: dict):
    user = db.users.find_one({"email": data["email"]})
    
    if not user or not verify_password(data["password"], user["password"]):
        return {"error": "Invalid credentials"}

    return {
        "message": "Login success",
        "user_id": str(user["_id"]),
        "role": user["role"]
    }

# ---------------- JOBS ----------------

@app.post("/create-job")
def create_job(job: Job):
    db.jobs.insert_one(job.dict())
    return {"message": "Job created"}

@app.get("/jobs")
def get_jobs():
    jobs = []
    for job in db.jobs.find():
        job["_id"] = str(job["_id"])
        jobs.append(job)
    return jobs

# ---------------- APPLY ----------------

@app.post("/apply/{job_id}")
async def apply(job_id: str, user_id: str, file: UploadFile = File(...)):
    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as f:
        f.write(await file.read())

    db.applications.insert_one({
        "job_id": job_id,
        "user_id": user_id,
        "resume": file_path
    })

    return {"message": "Applied successfully"}