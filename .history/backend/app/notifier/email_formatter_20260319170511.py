def format_email_content(result):
    """
    result = {
        "high_priority": [...],
        "other_matches": [...]
    }
    """

    high = result.get("high_priority", [])
    other = result.get("other_matches", [])

    content = []

    # Header
    total_jobs = len(high) + len(other)
    content.append(f"📊 Weekly Job Matches ({total_jobs} found)\n")

    # ---------------------------
    # HIGH PRIORITY SECTION
    # ---------------------------
    if high:
        content.append("🔥 Top Matches:\n")

        for job in high[:10]:  # limit
            content.append(
                f"- {job['title']} | {job['company']} | {job['country']}\n"
                f"  Experience: {job['experience']} years\n"
                f"  Apply: {job['apply_link']}\n"
            )

    # ---------------------------
    # OTHER MATCHES
    # ---------------------------
    if other:
        content.append("\n📌 Other Matches:\n")

        for job in other[:10]:
            content.append(
                f"- {job['title']} | {job['company']} | {job['country']}\n"
                f"  Apply: {job['apply_link']}\n"
            )

    return "\n".join(content)