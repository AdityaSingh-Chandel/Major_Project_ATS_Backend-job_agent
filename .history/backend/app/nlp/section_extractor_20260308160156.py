import re


SECTION_HEADERS = [
    "education",
    "experience",
    "projects",
    "skills",
    "technical skills",
    "work experience",
    "professional experience"
]


def extract_sections(text):

    text_lower = text.lower()

    sections = {}

    for header in SECTION_HEADERS:

        pattern = rf"{header}\n(.*?)(?=\n[A-Z ]{{3,}}|\Z)"

        match = re.search(pattern, text_lower, re.DOTALL)

        if match:
            sections[header] = match.group(1).strip()

    return sections