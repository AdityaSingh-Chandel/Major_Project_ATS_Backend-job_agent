from fastapi import APIRouter, UploadFile, File, Form
from app.services.ats_service import analyze_resume

router = APIRouter()

@router.post("/ats-score")

async def ats_score(
        resume: UploadFile = File(...),
        job_description: str = Form(...)
):

    result = analyze_resume(resume.file, job_description)

    return result