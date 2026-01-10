from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uuid
import os

# 🔥 AI Refiner
from ai_refiner import refine_resume

# 📄 Resume templates
from templates.classic import generate_classic_resume
from templates.modern import generate_modern_resume
from templates.two_column import generate_two_column_resume

app = FastAPI()

# ✅ CORS FIX (VERY IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow GitHub Pages
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ensure resumes folder exists
os.makedirs("resumes", exist_ok=True)


class ResumeInput(BaseModel):
    name: str
    email: str
    phone: str
    address: str
    linkedin: str
    job_role: str
    summary: str
    skills: str
    education: str
    projects: str
    achievements: str
    certifications: str
    template: str


@app.get("/")
def home():
    return {"status": "Backend running"}


@app.post("/generate-resume")
def generate_resume(data: ResumeInput):
    try:
        file_name = f"resume_{uuid.uuid4().hex}.pdf"
        file_path = f"resumes/{file_name}"

        refined = refine_resume(data)

        data.summary = refined["summary"]
        data.skills = refined["skills"]
        data.projects = refined["projects"]
        data.achievements = refined["achievements"]

        template = data.template.lower()

        if template == "classic":
            generate_classic_resume(file_path, data)
        elif template == "modern":
            generate_modern_resume(file_path, data)
        elif template == "two_column":
            generate_two_column_resume(file_path, data)
        else:
            return {"error": "Invalid template"}

        return FileResponse(
            path=file_path,
            filename=file_name,
            media_type="application/pdf"
        )

    except Exception as e:
        return {"error": str(e)}