from app.nlp.resume_parser import parse_resume
from app.nlp.text_cleaner import clean_text
from app.nlp.skill_extractor import extract_skills
from app.nlp.quantification_checker import quantification_analysis

from app.nlp.section_extractor import extract_sections

from app.scoring.ats_scorer import (
    semantic_score,
    keyword_score,
    skill_density_score,
    resume_structure_score,
    experience_relevance,
    skill_context_strength,
    final_ats_score
)

def analyze_resume(file, jd):

    resume_text = parse_resume(file)

    resume_clean = clean_text(resume_text)

    jd_clean = clean_text(jd)

    resume_skills = extract_skills(resume_clean)

    jd_skills = extract_skills(jd_clean)

    matched = list(set(resume_skills) & set(jd_skills))

    missing = list(set(jd_skills) - set(resume_skills))

    keyword = keyword_score(matched, jd_skills)

    semantic = semantic_score(resume_clean, jd_clean)

    sections = extract_sections(resume_text)

    quant_percent, quant_msg = quantification_analysis(sections)
    # quant_percent, quant_msg = quantification_analysis(resume_text)

    experience = experience_relevance(resume_clean, jd_clean)

    context = skill_context_strength(resume_text, matched)

    structure = resume_structure_score(resume_text)

    density = skill_density_score(resume_clean, matched)

    ats_score = final_ats_score(
        keyword,
        semantic,
        quant_percent,
        experience,
        context,
        structure,
        density
    )

    return {

        "ATS Score": ats_score,

        "Matched Skills": matched,

        "Missing Skills": missing,

        "Keyword Match Score": keyword,

        "Semantic Similarity Score": semantic,

        "Quantification Score": quant_percent,

        "Quantification Feedback": quant_msg,

        "Experience Relevance Score": experience,

        "Skill Context Strength": context,

        "Resume Structure Score": structure,

        "Skill Density Score": density
    }