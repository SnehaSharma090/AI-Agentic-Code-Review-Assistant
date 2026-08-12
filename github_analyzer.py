import git
import os
import uuid
from reviewer import review_code


def clone_repo(repo_url):
    """
    Clone the GitHub repository into a temporary folder
    """

    folder_name = "repo_" + str(uuid.uuid4())[:6]

    git.Repo.clone_from(repo_url, folder_name, depth=1)

    return folder_name


def get_python_files(repo_path):
    """
    Find all Python files in the repository
    """

    python_files = []

    for root, dirs, files in os.walk(repo_path):

        for file in files:

            if file.endswith(".py"):
                full_path = os.path.join(root, file)
                python_files.append(full_path)

    return python_files


def analyze_repo(repo_url):
    """
    Analyze all Python files in a GitHub repository
    """

    repo_path = clone_repo(repo_url)

    python_files = get_python_files(repo_path)

    results = {}

    for file_path in python_files:

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                code = f.read()

            analysis = review_code(code)

            results[file_path] = analysis

        except Exception as e:

            results[file_path] = f"Error analyzing file: {str(e)}"

    return results