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

    return min(density * 50, 1.0)


def structure_score(sections):

    expected = ["skills","projects","experience","education"]

    found = 0

    for sec in expected:
        if sec in sections:
            found += 1

    return found / len(expected)


def compute_ats_without_jd(
    quant_score,
    skills,
    text,
    sections,
    project_count
):

    quantification = min(quant_score/5,1.0)

    skill_density_score = skill_density(skills,text)

    structure = structure_score(sections)

    impact = min(count_impact_verbs(text)/10,1.0)

    project_quality = min(project_count/3,1.0)

    ats = (
        quantification * 50 +
        skill_density_score * 10 +
        structure * 10 +
        impact * 5 +
        project_quality * 5
    )

    return float(round(min(ats,100),2))