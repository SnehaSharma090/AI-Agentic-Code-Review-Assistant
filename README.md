# AI Agentic Code Review Assistant

An interactive Python-based code review assistant that analyzes source code for bugs, security issues, structural problems, code quality concerns, and improvement opportunities.

## Overview

The project combines multiple analysis modules into a single Streamlit application. It is designed to make code review more accessible by providing explanations, suggestions, coding-standard guidance, and automated fix recommendations.

## Features

- 🔎 Multi-language code analysis
- 🐞 Bug detection
- 🔐 Security analysis
- 🧩 AST-based code structure analysis
- 💡 Code improvement suggestions
- 📖 Code explanation
- 🧠 RAG-based coding-standard guidance
- 🛠️ Auto-fix suggestions
- 🐙 GitHub repository analysis
- 📊 Interactive Streamlit dashboard
- 🎚️ Beginner, Intermediate, and Advanced review modes

## How It Works

The review pipeline detects the programming language and sends the submitted code through the relevant analysis modules. The assistant combines structural analysis, bug detection, security checks, suggestions, explanations, coding rules, and auto-fix recommendations into a single review result.

### Analysis Modes

| Mode | Analysis |
| --- | --- |
| Beginner | Bug detection |
| Intermediate | Bug detection + security analysis |
| Advanced | Structure + bug + security analysis + additional review features |

## Tech Stack

- Python
- Streamlit
- Abstract Syntax Tree (AST) analysis
- Pandas
- Rule-based static analysis
- RAG-based coding standards
- GitHub integration

## Project Structure

```text
AI-Agentic-Code-Review-Assistant/
├── app.py
├── reviewer.py
├── agent_manager.py
├── analyzer.py
├── ast_analyzer.py
├── bug_detector.py
├── security_checker.py
├── complexity.py
├── code_explainer.py
├── language_detector.py
├── github_analyzer.py
├── suggestion_engine.py
├── auto_fix.py
├── auto_fix_engine.py
├── rag_engine.py
├── knowledge_base/
└── README.md
```

## Run Locally

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install the required Python dependencies used by the project.
4. Start the Streamlit application:

```bash
streamlit run app.py
```

5. Open the local Streamlit URL shown in the terminal.

## Why This Project?

The goal is to explore how software engineering practices, static analysis, automation, and AI-assisted workflows can work together to improve the code review process.

## 👩‍💻 Author

**Sneha Sharma**  
GitHub: [@SnehaSharma090](https://github.com/SnehaSharma090)

## 💙 Enjoyed the project?

If you found this project useful or interesting, feel free to ⭐ **star the repository** and **follow me on GitHub**. Your support genuinely motivates me to keep building, learning, and sharing more projects! 🚀

**Thanks for stopping by!** 🙌
