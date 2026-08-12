import ast

def analyze_structure(code):

    issues = []

    try:
        tree = ast.parse(code)

        for node in ast.walk(tree):

            if isinstance(node, ast.While):
                if isinstance(node.test, ast.Constant) and node.test.value == True:
                    issues.append("Possible infinite loop detected")

            if isinstance(node, ast.Call):
                if hasattr(node.func, "id") and node.func.id == "eval":
                    issues.append("Dangerous use of eval()")

    except:
        issues.append("Syntax error in code")

    return issues