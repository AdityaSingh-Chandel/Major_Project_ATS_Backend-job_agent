SECTION_KEYWORDS = {
    "projects": ["projects", "personal projects", "key projects"],
    "experience": ["experience"],
    "skills": ["skills", "technical skills"],
    "education": ["education"]
}

STOP_SECTIONS = [
    "certifications",
    "achievements",
    "courses",
    "coursework",
    "certificates"
]


def extract_sections(text):

    lines = text.split("\n")

    sections = {}
    current_section = None

    for line in lines:

        clean_line = line.strip().lower()

        if len(clean_line) == 0:
            continue

        # stop unwanted sectionsSSS
        if any(stop in clean_line for stop in STOP_SECTIONS):
            current_section = None
            continue

        # detect valid section headers
        for section, headers in SECTION_KEYWORDS.items():

            if clean_line in headers:
                current_section = section
                sections[current_section] = ""
                break

        else:
            if current_section:
                sections[current_section] += line + "\n"

    return sections

# import re


# SECTION_HEADERS = {
#     "projects": ["projects", "personal projects", "key projects"],
#     "experience": ["experience", "work experience", "professional experience"],
#     "skills": ["skills", "technical skills"],
#     "education": ["education"]
# }


# def extract_sections(text):

#     lines = text.split("\n")

#     sections = {}

#     current_section = None

#     for line in lines:

#         clean_line = line.strip().lower()

#         # check if line is a section header
#         for section, headers in SECTION_HEADERS.items():

#             if clean_line in headers:

#                 current_section = section
#                 sections[current_section] = ""
#                 break

#         else:

#             if current_section:
#                 sections[current_section] += line + "\n"

#     return sections




# import re


# SECTION_HEADERS = [
#     "education",
#     "experience",
#     "projects",
#     "skills",
#     "technical skills",
#     "work experience",
#     "professional experience"
# ]


# def extract_sections(text):

#     text_lower = text.lower()

#     sections = {}

#     for header in SECTION_HEADERS:

#         pattern = rf"{header}\n(.*?)(?=\n[A-Z ]{{3,}}|\Z)"

#         match = re.search(pattern, text_lower, re.DOTALL)

#         if match:
#             sections[header] = match.group(1).strip()

#     return sections