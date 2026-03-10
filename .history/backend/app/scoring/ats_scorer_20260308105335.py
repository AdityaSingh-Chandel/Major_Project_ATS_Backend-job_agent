from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')

def semantic_score(resume_text, jd_text):

    emb1 = model.encode([resume_text])

    emb2 = model.encode([jd_text])

    score = cosine_similarity(emb1, emb2)[0][0]

    return float(score)



def calculate_ats_score(skill_match_ratio, semantic):

    keyword_weight = 0.6

    semantic_weight = 0.4

    score = (skill_match_ratio * keyword_weight +
             semantic * semantic_weight)

    return round(score * 100, 2)