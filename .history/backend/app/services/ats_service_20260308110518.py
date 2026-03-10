from app.nlp.resume_parser import parse_resume
from app.nlp.text_cleaner import clean_text
from app.nlp.skill_extractor import extract_skills
from app.scoring.ats_scorer import semantic_score, calculate_ats_score

def analyze_resume(file, jd):

    resume_text = parse_resume(file)

    resume_clean = clean_text(resume_text)

    jd_clean = clean_text(jd)

    resume_skills = extract_skills(resume_clean)

    jd_skills = extract_skills(jd_clean)

    matched = list(set(resume_skills) & set(jd_skills))

    missing = list(set(jd_skills) - set(resume_skills))

    if len(jd_skills) == 0:
        skill_ratio = 0
    else:
        skill_ratio = len(matched) / len(jd_skills)

    semantic = semantic_score(resume_clean, jd_clean)

    ats_score = calculate_ats_score(skill_ratio, semantic)

    return {
        "ats_score": ats_score,
        "matched_skills": matched,
        "missing_skills": missing
    }