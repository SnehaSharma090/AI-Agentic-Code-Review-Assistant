def code_quality_score(bugs, security, complexity):

    score = 100

    score -= len(bugs) * 10
    score -= len(security) * 15

    if complexity > 10:
        score -= 10

    if score < 0:
        score = 0

    return score