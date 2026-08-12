def generate_auto_fixes(code):

    fixes = []

    if "password =" in code:

        fixes.append({
            "issue": "Hardcoded password detected",
            "fix": """Use environment variables instead:

import os
password = os.getenv("APP_PASSWORD")
"""
        })

    if "eval(" in code:

        fixes.append({
            "issue": "Unsafe eval() usage",
            "fix": """Avoid eval(). Use safe function calls instead:

print("hello")
"""
        })

    if "while True" in code:

        fixes.append({
            "issue": "Infinite loop risk",
            "fix": """Add exit condition:

while True:
    name = input("Enter name")
    if name == "exit":
        break
"""
        })

    return fixes