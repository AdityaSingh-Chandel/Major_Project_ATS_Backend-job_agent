def calculate_confidence(score):

    if score >= 80:
        return "High"

    if score >= 60:
        return "Medium"

    return "Low"