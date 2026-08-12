def detect_bugs(code):

    bugs = []

    if "while True" in code:
        bugs.append("Infinite loop risk")

    if "except:" in code:
        bugs.append("Bare except block detected")

    return bugs