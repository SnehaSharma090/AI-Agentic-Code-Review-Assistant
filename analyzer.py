def static_analysis(code):

    issues = []

    if "password =" in code:
        issues.append("Hardcoded password detected")

    if "eval(" in code:
        issues.append("Use of dangerous eval() function")

    if "input(" in code and "int(" not in code:
        issues.append("Input validation missing")

    return issues