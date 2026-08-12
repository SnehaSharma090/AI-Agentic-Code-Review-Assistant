def generate_suggestions(code):

    suggestions = []

    if "password =" in code:
        suggestions.append({
            "issue": "Hardcoded password detected",
            "fix": """Use environment variables instead:

import os
password = os.getenv("APP_PASSWORD")
"""
        })

    if "while True" in code:
        suggestions.append({
            "issue": "Infinite loop risk",
            "fix": """Add a break condition:

while True:
    name = input("Enter name")
    if name == "exit":
        break
"""
        })

    if "eval(" in code:
        suggestions.append({
            "issue": "Dangerous eval() usage",
            "fix": """Avoid eval() and use safer alternatives:

# Instead of eval()
print("hello")
"""
        })

    if "print(" in code:
        suggestions.append({
            "issue": "Use logging instead of print",
            "fix": """Use logging module:

import logging

logging.info("message")
"""
        })

    return suggestions