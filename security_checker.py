def security_check(code):

    issues = []

    if "password =" in code:
        issues.append("Hardcoded password detected")

    if "exec(" in code:
        issues.append("Dangerous exec() usage")

    if "input(" in code:
        issues.append("User input should be validated")

    return issues