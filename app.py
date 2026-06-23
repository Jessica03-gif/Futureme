
import streamlit as st
import joblib
import os
from auth import register_user, login_user

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="FutureMe GPT",
    layout="wide"
)

# ---------------- CSS ----------------

st.markdown("""
<style>

.stApp {
    background-color: #0E1117;
}

.gradient-header {
    background: linear-gradient(90deg,#4F46E5,#06B6D4);
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SESSION ----------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ---------------- LOAD MODEL ----------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, "models", "career_model.pkl")

model = joblib.load(model_path)

# ---------------- FUNCTIONS ----------------

def predict_career(skills):
    return model.predict([skills.lower()])[0]


def predict_salary(career):

    salary_map = {
        "AI Engineer": "₹8 - ₹20 LPA",
        "Data Scientist": "₹7 - ₹18 LPA",
        "Data Analyst": "₹4 - ₹10 LPA",
        "Software Engineer": "₹6 - ₹15 LPA",
        "Full Stack Developer": "₹5 - ₹14 LPA",
        "Frontend Developer": "₹4 - ₹12 LPA",
        "Backend Developer": "₹5 - ₹13 LPA",
        "Cloud Engineer": "₹7 - ₹18 LPA",
        "DevOps Engineer": "₹6 - ₹16 LPA",
        "Generative AI Engineer": "₹10 - ₹25 LPA"
    }

    return salary_map.get(career, "₹4 - ₹12 LPA")


def skill_gap(skills, career):

    career_skills = {

        "AI Engineer": [
            "python",
            "machine learning",
            "deep learning",
            "aws"
        ],

        "Data Scientist": [
            "python",
            "sql",
            "statistics",
            "machine learning"
        ],

        "Data Analyst": [
            "excel",
            "sql",
            "power bi",
            "python"
        ],

        "Software Engineer": [
            "python",
            "java",
            "dsa",
            "git"
        ],

        "Full Stack Developer": [
            "html",
            "css",
            "javascript",
            "react",
            "nodejs"
        ],

        "Frontend Developer": [
            "html",
            "css",
            "javascript",
            "react"
        ],

        "Backend Developer": [
            "python",
            "django",
            "sql",
            "api"
        ],

        "Cloud Engineer": [
            "aws",
            "docker",
            "kubernetes",
            "linux"
        ],

        "DevOps Engineer": [
            "docker",
            "kubernetes",
            "linux",
            "jenkins"
        ],

        "Generative AI Engineer": [
            "python",
            "llm",
            "langchain",
            "rag"
        ]
    }

    required = career_skills.get(career, [])

    user_skills = skills.lower().replace(" ", "")

    missing = []

    for skill in required:
        if skill.lower().replace(" ", "") not in user_skills:
            missing.append(skill)

    return missing


def roadmap(career, missing_skills):

    plan = []

    plan.append(f"Target Career: {career}")

    if len(missing_skills) == 0:

        plan.append("Build Advanced Projects")
        plan.append("Create GitHub Portfolio")
        plan.append("Create Resume")
        plan.append("Practice Interviews")

        return plan

    month = 1

    for skill in missing_skills:
        plan.append(f"Month {month}: Learn {skill}")
        month += 1

    plan.append(f"Month {month}: Build {career} Project")
    month += 1

    plan.append(f"Month {month}: Resume + LinkedIn")
    month += 1

    plan.append(f"Month {month}: Interview Preparation")

    return plan

# ---------------- LOGIN PAGE ----------------

if not st.session_state.logged_in:

    st.markdown("""
    <h1 style='text-align:center;color:white;'>
     FutureMe GPT
    </h1>

    <h4 style='text-align:center;color:lightgray;'>
    AI Powered Career Guidance Platform
    </h4>
    """, unsafe_allow_html=True)

    st.markdown("---")

    choice = st.radio(
        "Choose Option",
        ["Login", "Register"],
        horizontal=True
    )

    username = st.text_input("👤 Username")

    password = st.text_input(
        " Password",
        type="password"
    )

    if choice == "Register":

        if st.button("Register"):

            if username and password:

                register_user(username, password)
                st.success(" Registered Successfully")

            else:
                st.warning("Please fill all fields")

    if choice == "Login":

        if st.button("Login"):

            if login_user(username, password):

                st.session_state.logged_in = True
                st.rerun()

            else:
                st.error(" Invalid Credentials")

# ---------------- DASHBOARD ----------------

else:

    st.markdown("""
    <div class="gradient-header">
        <h1> FutureMe GPT Dashboard</h1>
        <h3>AI Powered Career Guidance</h3>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    c1, c2 = st.columns(2)

    with c1:
        st.metric("Career Paths", "15+")

    with c2:
        st.metric("Average Salary", "₹12 LPA")

    st.divider()

    skills = st.text_area(
        "Enter Your Skills",
        placeholder="python sql machine learning"
    )

    if st.button("Analyze Career"):

        if skills.strip() == "":
            st.warning("Please enter skills")

        else:

            career = predict_career(skills)

            salary = predict_salary(career)

            missing = skill_gap(skills, career)

            plan = roadmap(career, missing)

            col1, col2 = st.columns(2)

            with col1:
                st.success(f" Career: {career}")

            with col2:
                st.info(f" Salary: {salary}")

            st.subheader(" Skill Gap Analysis")

            if len(missing) > 0:

                for skill in missing:
                    st.warning(skill)

            else:
                st.success(" No major skill gaps found")

            st.subheader("🛣 Learning Roadmap")

            for step in plan:
                st.write(step)

    st.divider()

    if st.button(" Logout"):

        st.session_state.logged_in = False
        st.rerun()

