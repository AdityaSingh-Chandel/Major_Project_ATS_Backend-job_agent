from fastapi import APIRouter, UploadFile, File
from app.services.ats_no_jd_service import run_ats_without_jd

router = APIRouter()

@router.post("/ats-without-jd")

async def ats_without_jd(file: UploadFile = File(...)):

    result = run_ats_without_jd(file.file)

    return result