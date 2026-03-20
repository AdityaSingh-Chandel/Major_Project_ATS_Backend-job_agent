from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')

# def semantic_score(resume_text, jd_text):

#     emb1 = model.encode([resume_text])

#     emb2 = model.encode([jd_text])

#     score = cosine_similarity(emb1, emb2)[0][0]

#     return float(score)

def semantic_score(resume_text, jd_text):

    emb1 = model.encode([resume_text])
    emb2 = model.encode([jd_text])

    score = cosine_similarity(emb1, emb2)[0][0]

    return float(score * 100)


def calculate_ats_score(skill_match_ratio, semantic):

    keyword_weight = 0.6

    semantic_weight = 0.4

    score = (skill_match_ratio * keyword_weight +
             semantic * semantic_weight)

    return round(score * 100, 2)


def skill_density_score(resume_text, matched_skills):

    count = 0

    for skill in matched_skills:
        count += resume_text.count(skill)

    length = len(resume_text.split())

    if length == 0:
        return 0

    density = (count / length) * 1000

    return min(density, 100)


def resume_structure_score(text):

    sections = ["experience", "projects", "skills", "education"]

    found = 0

    for s in sections:
        if s in text.lower():
            found += 1

    score = (found / len(sections)) * 100

    return score 


# from sentence_transformers import SentenceTransformer
# from sklearn.metrics.pairwise import cosine_similarity

# model = SentenceTransformer("all-MiniLM-L6-v2")

def experience_relevance(resume_text, jd_text):

    emb1 = model.encode([resume_text])
    emb2 = model.encode([jd_text])

    score = cosine_similarity(emb1, emb2)[0][0]

    return float(score * 100) 



def keyword_score(matched, jd_skills):

    if len(jd_skills) == 0:
        return 0

    return (len(matched) / len(jd_skills)) * 100

def skill_context_strength(text, matched_skills):

    strong_lines = 0
    lines = text.split("\n")

    for line in lines:
        for skill in matched_skills:

            if skill in line and len(line.split()) > 5:
                strong_lines += 1
                break

    total_lines = len(lines)

    if total_lines == 0:
        return 0

    score = (strong_lines / total_lines) * 100

    return score



def final_ats_score(
        keyword,
        semantic,
        quantification,
        experience,
        context,
        structure,
        density
):

    score = (
        keyword * 0.25 +
        semantic * 0.25 +
        quantification * 0.20 +
        experience * 0.10 +
        context * 0.10 +
        structure * 0.05 +
        density * 0.05
    )

    return round(score, 2)


class ATSScorer:

    def score_resume_with_jd(self, resume_text, jd_text):
        semantic = semantic_score(resume_text, jd_text)

        # For now simple logic (can expand later)
        score = semantic

        missing_skills = []  # placeholder (we improve later)

        return score, missing_skills