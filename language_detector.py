def detect_language(code):

    code = code.lower()

    # Python detection
    if "def " in code or "import " in code or "print(" in code:
        return "Python"

    # Java detection
    if "public static void main" in code or "system.out.println" in code:
        return "Java"

    # JavaScript detection
    if "console.log" in code or "function(" in code:
        return "JavaScript"

    # C++ detection
    if "#include" in code or "cout <<" in code:
        return "C++"

    # C detection
    if "#include<stdio.h>" in code:
        return "C"

    return "Unknown"