from reviewer import review_code


def generate_pr_comments(code):

    language, structure, security, bugs, suggestions, explanation, score = review_code(code)

    comments = []

    for issue in structure:
        comments.append(f"Structure Issue: {issue}")

    for issue in security:
        comments.append(f"Security Concern: {issue}")

    for issue in bugs:
        comments.append(f"Bug Risk: {issue}")

    for tip in suggestions:
        comments.append(f"Suggestion: {tip['issue']}")

    return comments