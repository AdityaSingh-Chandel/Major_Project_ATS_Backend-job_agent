from app.nlp.resume_parser import parse_resume
from app.nlp.text_cleaner import clean_text
from app.nlp.skill_extractor import extract_skills
from app.nlp.section_extractor import extract_sections
from app.nlp.quantification_checker import quantification_analysis

from app.scoring.ats_no_jd_scorer import compute_ats_without_jd
from app.utils.confidence_calculator import calculate_confidence


def run_ats_without_jd(file):

    text = parse_resume(file)

    clean = clean_text(text)

    skills = extract_skills(clean)

    sections = extract_sections(clean)


    quant_percent, quant_message = quantification_analysis(sections)


    score_data = compute_ats_without_jd(
        quant_percent,
        skills,
        clean,
        sections,
        quant_message
    )


    confidence = calculate_confidence(score_data["ATS Score"])


    reasons = []

    if score_data["Quantification Score"] >= 70:
        reasons.append("Strong quantified impact in projects/experience")

    elif score_data["Quantification Score"] < 40:
        reasons.append("Weak measurable achievements")

    if score_data["Skill Context Strength"] < 40:
        reasons.append("Skills not strongly demonstrated in context")

    if score_data["Resume Structure Score"] >= 80:
        reasons.append("Well structured resume")


    response = {

        "ATS Score": score_data["ATS Score"],

        "Confidence": confidence,

        **score_data,

        "Reason": reasons
    }

    return response


# from app.nlp.resume_parser import parse_resume
# from app.nlp.text_cleaner import clean_text
# from app.nlp.skill_extractor import extract_skills

# from app.nlp.quantification_checker import quantification_analysis
# from app.nlp.section_extractor import extract_sections

# from app.scoring.ats_no_jd_scorer import compute_ats_without_jd
# from app.utils.confidence_calculator import calculate_confidence



# def run_ats_without_jd(file):
#     text = parse_resume(file)

#     print("PARSED TEXT:", text)

#     clean = clean_text(text)

#     sections = extract_sections(clean)

#     print("SECTIONS:", sections.keys())

#     for sec, content in sections.items():
#         print(sec, ":", content)

#     # text = parse_resume(file)

#     # clean = clean_text(text)

#     skills = extract_skills(clean)

#     # sections = extract_sections(clean)

#     project_text = sections.get("projects","")
#     experience_text = sections.get("experience","")

#     quant_percent, quant_message = quantification_analysis(
#         project_text,
#         experience_text
#     )

#     # sections = extract_sections(clean)

#     # quant_percent, quant_message = quantification_analysis(clean)


#     score_data = compute_ats_without_jd(
#         quant_percent,
#         skills,
#         clean,
#         sections,
#         quant_message
#     )


#     confidence = calculate_confidence(score_data["ATS Score"])


#     reasons = []

#     if score_data["Quantification Score"] >= 70:
#         reasons.append("Strong quantified impact in experience/projects")

#     elif score_data["Quantification Score"] < 40:
#         reasons.append("Weak measurable achievements")

#     if score_data["Skill Context Strength"] < 40:
#         reasons.append("Skills not strongly demonstrated in context")

#     if score_data["Resume Structure Score"] >= 80:
#         reasons.append("Well structured resume")


#     response = {

#         "ATS Score": score_data["ATS Score"],

#         "Confidence": confidence,

#         **score_data,

#         "Reason": reasons
#     }

#     return response