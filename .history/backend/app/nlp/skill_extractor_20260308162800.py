# import json

# def extract_skills(text):

#     with open("models/skill_keywords.json") as f:
#         skills = json.load(f)

#     found = []

#     for skill in skills:
#         if skill in text:
#             found.append(skill)

#     return list(set(found))


import spacy

nlp = spacy.load("en_core_web_sm")

def extract_skills(text):

    doc = nlp(text)

    skills = []

    for token in doc:

        if token.pos_ in ["NOUN", "PROPN"]:

            skills.append(token.text.lower())

    return list(set(skills))