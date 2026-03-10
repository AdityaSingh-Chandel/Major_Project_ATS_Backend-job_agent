import json

def extract_skills(text):

    with open("models/skill_keywords.json") as f:
        skills = json.load(f)

    found = []

    for skill in skills:
        if skill in text:
            found.append(skill)

    return list(set(found))