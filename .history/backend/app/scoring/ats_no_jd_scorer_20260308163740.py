import re

impact_verbs = [
    "engineered","implemented","optimized","designed",
    "developed","built","automated","deployed",
    "integrated","improved"
]


def count_impact_verbs(text):

    text = text.lower()
    count = 0

    for verb in impact_verbs:
        count += text.count(verb)

    return count


def skill_density(skills, text):

    words = len(text.split())

    if words == 0:
        return 0.0

    density = len(skills) / words

    density = min(density * 50, 1.0)

    return density * 100


def structure_score(sections):

    expected = ["skills","projects","experience","education"]

    found = 0

    for sec in expected:
        if sec in sections:
            found += 1

    score = found / len(expected)

    return score * 100


def skill_context_strength(skills, text):

    matches = 0

    for skill in skills:
        pattern = rf"(developed|built|implemented|designed|optimized).+{skill}"
        if re.search(pattern, text.lower()):
            matches += 1

    if len(skills) == 0:
        return 0

    score = matches / len(skills)

    return score * 100


def compute_ats_without_jd(
    quant_percent,
    skills,
    text,
    sections,
    quant_message
):

    quant_score = quant_percent

    skill_context = skill_context_strength(skills,text)

    density_score = skill_density(skills,text)

    structure = structure_score(sections)

    impact_score = min(count_impact_verbs(text)/10,1.0) * 100

    project_quality = min(len(sections.get("projects","").split("\n"))/3,1.0) * 100


    ats_score = (
        quant_score * 0.50 +
        skill_context * 0.20 +
        density_score * 0.10 +
        structure * 0.10 +
        impact_score * 0.05 +
        project_quality * 0.05
    )

    return {

        "ATS Score": float(round(ats_score,2)),

        "Quantification Score": float(round(quant_score,2)),
        "Quantification Feedback": quant_message,

        "Skill Context Strength": float(round(skill_context,2)),

        "Resume Structure Score": float(round(structure,2)),

        "Skill Density Score": float(round(density_score,2))
    }