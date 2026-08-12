def load_rules():

    with open("knowledge_base/coding_rules.txt", "r") as f:
        rules = f.readlines()

    return rules


def retrieve_relevant_rules(code):

    rules = load_rules()

    results = []

    for rule in rules:

        if "password" in code and "password" in rule:
            results.append(rule)

        if "eval(" in code and "eval" in rule:
            results.append(rule)

        if "input(" in code and "input" in rule:
            results.append(rule)

        if "while True" in code and "loop" in rule:
            results.append(rule)

    return results