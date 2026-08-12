from ast_analyzer import analyze_structure
from security_checker import security_check
from bug_detector import detect_bugs
from suggestion_engine import generate_suggestions
from code_explainer import explain_code
from rag_engine import retrieve_relevant_rules
from language_detector import detect_language
from auto_fix_engine import generate_auto_fixes


def review_code(code, mode="Advanced"):

    auto_fixes = generate_auto_fixes(code)

    language = detect_language(code)

    structure = []
    security = []
    bugs = []

    # Beginner Mode
    if mode == "Beginner":

        bugs = detect_bugs(code)

    # Intermediate Mode
    elif mode == "Intermediate":

        bugs = detect_bugs(code)
        security = security_check(code)

    # Advanced Mode
    elif mode == "Advanced":

        structure = analyze_structure(code)
        security = security_check(code)
        bugs = detect_bugs(code)

    # Suggestions
    suggestions = generate_suggestions(code)

    # Explanation
    explanation = explain_code(code)

    # RAG Rules
    rag_rules = retrieve_relevant_rules(code)

    # Score Calculation
    score = 100

    score -= len(security) * 15
    score -= len(bugs) * 10
    score -= len(structure) * 5

    if score < 0:
        score = 0

    return (
        language,
        structure,
        security,
        bugs,
        suggestions,
        explanation,
        rag_rules,
        auto_fixes,
        score
    )