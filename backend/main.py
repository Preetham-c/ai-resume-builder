from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
import uuid
import os

# 🔥 AI Refiner
from backend.ai_refiner import refine_resume

# 📄 Resume templates
from backend.templates.classic import generate_classic_resume
from backend.templates.modern import generate_modern_resume
from backend.templates.two_column import generate_two_column_resume

app = FastAPI()

# ensure resumes folder exists
os.makedirs("backend/resumes", exist_ok=True)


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

    template: str  # classic | modern | two_column


@app.post("/generate-resume")
def generate_resume(data: ResumeInput):
    try:
        file_name = f"resume_{uuid.uuid4().hex}.pdf"
        file_path = f"backend/resumes/{file_name}"

        # 🔥 STEP 4 — AI REFINE (FIXED INDENTATION)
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
            return {
                "error": "Invalid template selected",
                "available_templates": ["classic", "modern", "two_column"]
            }

        return FileResponse(
            path=file_path,
            filename=file_name,
            media_type="application/pdf"
        )

    except Exception as e:
        return {
            "error": "PDF generation failed",
            "details": str(e)
        }