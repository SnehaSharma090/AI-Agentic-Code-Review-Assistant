from ast_analyzer import analyze_structure
from security_checker import security_check
from bug_detector import detect_bugs
from suggestion_engine import generate_suggestions
from code_explainer import explain_code


def run_agents(code):

    structure_agent = analyze_structure(code)
    security_agent = security_check(code)
    bug_agent = detect_bugs(code)
    suggestion_agent = generate_suggestions(code)
    explanation_agent = explain_code(code)

    return {
        "structure": structure_agent,
        "security": security_agent,
        "bugs": bug_agent,
        "suggestions": suggestion_agent,
        "explanation": explanation_agent
    }