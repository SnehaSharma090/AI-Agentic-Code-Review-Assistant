import streamlit as st
import pandas as pd
from reviewer import review_code
from github_analyzer import analyze_repo

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="AI Agentic Code Review Assistant",
    page_icon="🤖",
    layout="wide"
)

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

/* Entire App */
.stApp {
    background-color: #0D1117;
    color: white;
}
/* Streamlit Top Bar */
[data-testid="stHeader"] {
    background-color: #0D1117 !important;
    border-bottom: 1px solid #1F2937 !important;
}

[data-testid="stToolbar"] {
    background-color: #0D1117 !important;
}

[data-testid="stDecoration"] {
    background-color: #0D1117 !important;
}
/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #111827,
        #0F172A
    );
    border-right: 1px solid #1F2937;
}

/* Main Heading */
h1 {
    color: #00F5D4;
    font-size: 55px !important;
    font-weight: 800;
}

/* Subheadings */
h2, h3 {
    color: #38BDF8;
}

/* Text Area */
textarea {
    background-color: #161B22 !important;
    color: #E5E7EB !important;
    border-radius: 15px !important;
    border: 1px solid #30363D !important;
    font-size: 16px !important;
}

/* Buttons */
.stButton > button {

    background: linear-gradient(
        90deg,
        #00F5D4,
        #00BBF9
    );

    color: black;
    border: none;
    border-radius: 12px;
    height: 3.2em;
    font-size: 18px;
    font-weight: bold;
    transition: 0.3s;
}

.stButton > button:hover {

    transform: scale(1.02);
    box-shadow: 0px 0px 15px #00F5D4;
}

/* Tabs */
.stTabs [data-baseweb="tab"] {

    font-size: 18px;
    font-weight: 600;
    color: white;
}

/* Metrics */
[data-testid="metric-container"] {

    background: #161B22;
    border: 1px solid #30363D;
    padding: 20px;
    border-radius: 15px;
}

/* Success Box */
.stSuccess {

    background-color: #052E16 !important;
    color: #4ADE80 !important;
    border-radius: 10px;
}

/* Error Box */
.stError {

    background-color: #3F0D12 !important;
    border-radius: 10px;
}

/* Warning Box */
.stWarning {

    background-color: #3B2F0B !important;
    border-radius: 10px;
}

/* Info Box */
.stInfo {

    background-color: #082F49 !important;
    border-radius: 10px;
}

/* Upload Box */
[data-testid="stFileUploader"] {

    background: #161B22;
    border-radius: 15px;
    padding: 10px;
}

/* Code Block */
code {

    color: #00F5D4 !important;
}

/* Footer */
footer {

    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.image(
    "https://cdn-icons-png.flaticon.com/512/4712/4712027.png",
    width=120
)

st.sidebar.title("⚡ Features")

st.sidebar.info("""
✔ Multi-language Detection

✔ Beginner / Intermediate / Advanced Modes

✔ Bug Detection

✔ Security Analysis

✔ Code Explanation

✔ Auto Fix Suggestions

✔ RAG Coding Standards

✔ GitHub Repository Review

✔ Visual Dashboard
""")

# =========================================================
# HEADER
# =========================================================

st.markdown("""

# 🤖 AI Agentic Code Review Assistant

### 🚀 Next-Generation Multi-Language Static Code Analysis Platform

Detect bugs, security vulnerabilities, code smells, and coding standard violations instantly.

""")

# =========================================================
# MODE SELECTION
# =========================================================

mode = st.selectbox(
    "Select Analysis Level",
    ["Beginner", "Intermediate", "Advanced"]
)

# =========================================================
# TABS
# =========================================================

tab1, tab2 = st.tabs([
    "📝 Analyze Code",
    "📂 Analyze Repository"
])

# =========================================================
# ANALYZE CODE
# =========================================================

with tab1:

    uploaded_file = st.file_uploader(
        "Upload Code File",
        type=["py", "java", "js", "cpp"]
    )

    code = ""

    if uploaded_file:

        code = uploaded_file.read().decode("utf-8")

        st.success("File uploaded successfully")

    code = st.text_area(
        "Paste your code here",
        value=code,
        height=300
    )

    if st.button("🚀 Analyze Code"):

        if code.strip() == "":

            st.warning("Please paste or upload code.")

        else:

            (
                language,
                structure,
                security,
                bugs,
                suggestions,
                explanation,
                rag_rules,
                auto_fixes,
                score
            ) = review_code(code, mode)

            # =========================================================
            # LANGUAGE
            # =========================================================

            st.subheader("🌐 Detected Language")
            st.info(language)

            # =========================================================
            # SCORE
            # =========================================================

            st.subheader("🏆 Code Quality Score")

            if score > 80:

                st.success(
                    f"{score}/100 - Excellent Code Quality"
                )

            elif score > 50:

                st.warning(
                    f"{score}/100 - Moderate Code Quality"
                )

            else:

                st.error(
                    f"{score}/100 - Poor Code Quality"
                )

            # =========================================================
            # DASHBOARD
            # =========================================================

            st.subheader("📊 Analysis Dashboard")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Structure Issues",
                len(structure)
            )

            col2.metric(
                "Security Issues",
                len(security)
            )

            col3.metric(
                "Bugs Detected",
                len(bugs)
            )

            # =========================================================
            # CHART
            # =========================================================

            data = {
                "Category": [
                    "Structure",
                    "Security",
                    "Bugs"
                ],
                "Count": [
                    len(structure),
                    len(security),
                    len(bugs)
                ]
            }

            df = pd.DataFrame(data)

            st.bar_chart(
                df.set_index("Category")
            )

            st.divider()

            # =========================================================
            # STRUCTURE
            # =========================================================

            st.subheader("🏗 Structure Issues")

            if len(structure) == 0:

                st.success(
                    "No structure issues found"
                )

            for issue in structure:

                st.warning(issue)

            # =========================================================
            # SECURITY
            # =========================================================

            st.subheader("🔐 Security Issues")

            if len(security) == 0:

                st.success(
                    "No security issues found"
                )

            for issue in security:

                st.error(issue)

            # =========================================================
            # BUGS
            # =========================================================

            st.subheader("🐞 Bug Detection")

            if len(bugs) == 0:

                st.success(
                    "No bugs detected"
                )

            for issue in bugs:

                st.error(issue)

            # =========================================================
            # SUGGESTIONS
            # =========================================================

            st.subheader("💡 Suggestions")

            if len(suggestions) == 0:

                st.success(
                    "No suggestions needed"
                )

            for item in suggestions:

                st.warning(item["issue"])

                st.code(item["fix"])

            # =========================================================
            # CODE EXPLANATION
            # =========================================================

            st.subheader("📘 Code Explanation")

            for line in explanation:

                st.info(line)

            # =========================================================
            # RAG RULES
            # =========================================================

            st.subheader("📚 Coding Standards (RAG)")

            if len(rag_rules) == 0:

                st.success(
                    "No coding standard violations"
                )

            for rule in rag_rules:

                st.info(rule)

            # =========================================================
            # AUTO FIXES
            # =========================================================

            st.subheader("🛠 Automatic Code Fixes")

            if len(auto_fixes) == 0:

                st.success(
                    "No automatic fixes required"
                )

            for fix in auto_fixes:

                st.warning(fix["issue"])

                st.code(fix["fix"])

# =========================================================
# ANALYZE REPOSITORY
# =========================================================

with tab2:

    repo_url = st.text_input(
        "Enter GitHub Repository URL"
    )

    if st.button("📂 Analyze Repository"):

        if repo_url.strip() == "":

            st.warning(
                "Please enter repository URL"
            )

        else:

            with st.spinner(
                "Cloning and analyzing repository..."
            ):

                results = analyze_repo(repo_url)

            st.success(
                f"Total Files Analyzed: {len(results)}"
            )

            for file, result in results.items():

                st.subheader(f"📄 {file}")

                try:

                    (
                        language,
                        structure,
                        security,
                        bugs,
                        suggestions,
                        explanation,
                        rag_rules,
                        auto_fixes,
                        score
                    ) = result

                    st.info(
                        f"Detected Language: {language}"
                    )

                    st.success(
                        f"Code Quality Score: {score}/100"
                    )

                    for issue in structure + security + bugs:

                        st.warning(issue)

                except Exception as e:

                    st.error(str(e))

# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.markdown(
    "🚀 Developed by Sneha Sharma"
)