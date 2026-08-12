def explain_issue(issue):

    explanations = {
        "Hardcoded password detected":
        "Hardcoded passwords are insecure because attackers can easily read them from source code.",

        "Dangerous eval() usage":
        "eval() executes dynamic code and can allow attackers to run malicious commands.",

        "Possible infinite loop detected":
        "Infinite loops can freeze programs and consume CPU resources."
    }

    return explanations.get(issue, "This pattern may reduce code reliability.")