from app.nlp.resume_parser import parse_resume
from app.nlp.text_cleaner import clean_text
from app.nlp.skill_extractor import extract_skills
from app.nlp.section_extractor import extract_sections
from app.nlp.quantification_checker import quantification_score

from app.scoring.ats_no_jd_scorer import compute_ats_without_jd
from app.utils.confidence_calculator import calculate_confidence


def run_ats_without_jd(file):

    text = parse_resume(file)

    clean = clean_text(text)

    skills = extract_skills(clean)

    sections = extract_sections(clean)

    quant_score = quantification_score(clean)

    project_count = len(sections.get("projects","").split("\n"))

    ats_score = compute_ats_without_jd(
        quant_score,
        skills,
        clean,
        sections,
        project_count
    )

    confidence = calculate_confidence(ats_score)

    return {
        "ats_score": float(ats_score),
        "quantification_score": float(quant_score),
        "skills_detected": skills,
        "resume_sections": list(sections.keys()),
        "confidence": confidence
    }