import re

def quantification_analysis(text):

    lines = text.split("\n")
    lines = [l.strip() for l in lines if len(l.strip()) > 5]

    total_lines = len(lines)

    numeric_lines = 0

    for line in lines:
        if re.search(r'\d+', line):
            numeric_lines += 1

    if total_lines == 0:
        return 0, "No project or experience lines detected"

    percentage = (numeric_lines / total_lines) * 100

    if percentage >= 85:
        message = "Good quantification, No issues"

    elif percentage >= 60:
        message = "Little weak quantification and impact, Improve quantification"

    elif percentage >= 45:
        message = "Very weak quantification and impact"

    else:
        message = "Poor quantification and impact"

    return percentage, message