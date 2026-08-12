def auto_fix(code):

    fixes = []

    if "while True" in code:
        fixes.append(
"""Fix Suggestion:
Replace infinite loop with condition

Example:
while condition:
    # your logic
"""
        )

    if "password =" in code:
        fixes.append(
"""Fix Suggestion:
Avoid hardcoded passwords

Example:
import os
password = os.getenv("APP_PASSWORD")
"""
        )

    if "eval(" in code:
        fixes.append(
"""Fix Suggestion:
Avoid eval(). Use safe parsing instead.
"""
        )

    if len(fixes) == 0:
        fixes.append("No automatic fixes required.")

    return fixes