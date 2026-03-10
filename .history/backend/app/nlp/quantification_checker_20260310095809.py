import re


def quantification_analysis(sections):

    project_text = sections.get("projects", "")
    experience_text = sections.get("experience", "")

    combined_text = project_text + "\n" + experience_text


    lines = combined_text.split("\n")

    bullet_lines = []

    for line in lines:

        clean = line.strip()

        if len(clean) < 5:
            continue

        if re.match(r"^[\-•*▪]", clean):
            bullet_lines.append(clean)


    total_lines = len(bullet_lines)

    numeric_lines = 0


    for line in bullet_lines:

        if re.search(r"\d+(\.\d+)?\s*(%|x|k|m|users|records|requests|ms|seconds|accuracy)?", line.lower()):
            numeric_lines += 1


    if total_lines == 0:
        return 0.0, "No bullet points detected in project or experience sections"


    percentage = (numeric_lines / total_lines) * 100


    if percentage >= 85:
        message = "Good quantification, No issues"

    elif percentage >= 60:
        message = "Little weak quantification and impact, Improve quantification"

    elif percentage >= 45:
        message = "Very weak quantification and impact"

    else:
        message = "Poor quantification and impact"


    return round(float(percentage), 2), message


# import re


# def quantification_analysis(project_text, experience_text):

#     combined_text = ""

#     if project_text:
#         combined_text += project_text + "\n"

#     if experience_text:
#         combined_text += experience_text


#     lines = combined_text.split("\n")

#     lines = [l.strip() for l in lines if len(l.strip()) > 8]

#     total_lines = len(lines)

#     if total_lines == 0:
#         return 0.0, "No project or experience lines detected"


#     impact_pattern = r"\d+(\.\d+)?\s*(%|x|k|m|users|records|requests|ms|seconds|accuracy)"

#     numeric_lines = 0

#     for line in lines:

#         if re.search(impact_pattern, line.lower()):
#             numeric_lines += 1


#     percentage = (numeric_lines / total_lines) * 100


#     if percentage >= 85:
#         message = "Good quantification, No issues"

#     elif percentage >= 60:
#         message = "Little weak quantification and impact, Improve quantification"

#     elif percentage >= 45:
#         message = "Very weak quantification and impact"

#     else:
#         message = "Poor quantification and impact"


#     return float(round(percentage,2)), message