import ast

def cyclomatic_complexity(code):

    complexity = 1

    try:
        tree = ast.parse(code)

        for node in ast.walk(tree):

            if isinstance(node, (ast.If, ast.For, ast.While)):
                complexity += 1

    except:
        return 0

    return complexity