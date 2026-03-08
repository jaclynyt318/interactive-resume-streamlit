import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Yitong (Jacqueline) Ni | Interactive Resume",
    page_icon="📘",
    layout="wide"
)

# -----------------------------
# DATA
# -----------------------------
profile = {
    "name": "Yitong (Jacqueline) Ni",
    "title": "Master of Management Analytics Candidate | Data & Product Analytics",
    "location": "Toronto, ON",
    "phone": "(416) 880-3181",
    "email": "jaclyn.ni@rotman.utoronto.ca",
    "linkedin": "https://linkedin.com/in/yitong-jacqueline-ni-905678290/",
    "availability": "Available: July",
    "summary": (
        "Analytics graduate candidate with internship experience in AI enablement,"
        " data analysis, and dashboarding. Skilled in Python, SQL, R, Power BI,"
        " experimentation, predictive modeling, KPI design, and stakeholder-facing"
        " communication. Interested in analytics, growth, product, and AI-enabled business roles."
    )
}

skills_data = [
    ("Python", 92, "Programming"),
    ("SQL", 90, "Programming"),
    ("R", 82, "Programming"),
    ("SAS", 65, "Programming"),
    ("Excel", 90, "Tools"),
    ("Power BI", 86, "Tools"),
    ("Tableau", 80, "Tools"),
    ("SPSS", 72, "Tools"),
    ("A/B Testing", 88, "Quant"),
    ("Regression", 90, "Quant"),
    ("Classification", 86, "Quant"),
    ("Causal Inference", 76, "Quant"),
    ("KPI Governance", 84, "Business"),
    ("Root-Cause Analysis", 88, "Business"),
    ("Data Storytelling", 91, "Business"),
    ("Stakeholder Alignment", 87, "Business"),
]
skills_df = pd.DataFrame(skills_data, columns=["Skill", "Proficiency", "Category"])

education_df = pd.DataFrame([
    {
        "School": "University of Toronto – Rotman School of Management",
        "Program": "Master of Management Analytics (MMA), Candidate",
        "Location": "Toronto, ON",
        "Dates": "Aug 2025 – Nov 2026"
    },
    {
        "School": "University of Toronto Mississauga",
        "Program": "Honours B.Sc. in Applied Statistics & Psychology (High Distinction)",
        "Location": "Mississauga, ON",
        "Dates": "Sep 2021 – Jun 2025"
    }
])

experience_df = pd.DataFrame([
    {
        "Role": "AI Enablement Intern (Strategy)",
        "Organization": "CORA Group (Jonas Software)",
        "Location": "Toronto, ON",
        "Dates": "Jan 2026 – Apr 2026",
        "Type": "Internship",
        "Impact Score": 92
    },
    {
        "Role": "Data Analyst Intern",
        "Organization": "IBM",
        "Location": "Toronto, ON",
        "Dates": "May 2024 – Aug 2024",
        "Type": "Internship",
        "Impact Score": 85
    },
    {
        "Role": "AudioDiffusion-MNIST Project",
        "Organization": "Technical Project",
        "Location": "Toronto, ON",
        "Dates": "Nov 2025 – Dec 2025",
        "Type": "Project",
        "Impact Score": 84
    },
    {
        "Role": "HomeMatch Project",
        "Organization": "Technical Project",
        "Location": "Toronto, ON",
        "Dates": "Aug 2025 – Sep 2025",
        "Type": "Project",
        "Impact Score": 88
    },
    {
        "Role": "Wellness Ambassador",
        "Organization": "UTM Health & Counselling Centre",
        "Location": "Mississauga, ON",
        "Dates": "Oct 2023 – Apr 2025",
        "Type": "Leadership",
        "Impact Score": 74
    },
    {
        "Role": "Peer Support Volunteer",
        "Organization": "UTM Accessibility Services",
        "Location": "Mississauga, ON",
        "Dates": "Sep 2021 – Apr 2025",
        "Type": "Leadership",
        "Impact Score": 72
    },
])

project_details = {
    "AudioDiffusion-MNIST": [
        "Built a diffusion-based spoken-digit generator on AudioMNIST (~30K samples).",
        "Owned the end-to-end PyTorch/torchaudio pipeline including preprocessing and representation transforms.",
        "Compared waveform, spectrogram, and mel representations and recommended mel for stability.",
        "Defined quality gates using MSE, spectral/MFCC distances, and classifier-based intelligibility."
    ],
    "HomeMatch": [
        "Built a multi-page Streamlit + SQLite vacation-home recommender with browse/filter/favourites/social/analytics.",
        "Implemented collaborative filtering plus 0–100 rule/content scoring.",
        "Integrated OpenRouter LLM API for rationales and itinerary bullets with graceful fallback.",
        "Captured 1k+ views/favourites/searches for repeatable analysis on a prototype dataset."
    ],
    "CORA Group": [
        "Integrated transactional, support, and CRM signals into a reusable customer-health dataset for 10k+ customers.",
        "Benchmarked Logistic Regression, Random Forest, and XGBoost for churn/upsell prioritization.",
        "Calibrated thresholds around PR-AUC and recall to create action-ready risk tiers and monthly Top-N lists.",
        "Operationalized outputs through a CRM-ready dashboard and retention playbook."
    ],
    "IBM": [
        "Built a SQL/Python analysis pipeline and Power BI dashboard for delay drivers and KPI standardization.",
        "Produced a route/segment-level prioritized improvement list.",
        "Scoped interventions aimed to reduce delays by 25–40% (range-based estimate)."
    ]
}

coursework = {
    "MMA Coursework": [
        "Structuring & Visualizing Data",
        "Modelling Tools for Predictive Analytics",
        "Tools for Probabilistic Models & Prescriptive Analytics",
        "AI and Deep Learning Tools",
        "Applications of Large Language Models",
        "Optimizing Supply Chain Management & Logistics",
        "Healthcare Analytics",
        "Analytics for Marketing Strategy",
    ],
    "UTM Coursework": [
        "Regression Analysis",
        "Experimental Design",
        "Surveys, Sampling & Observational Data",
        "Applied Multivariate Statistics",
        "Introduction to Statistical Learning",
        "Research Design & Analysis",
    ]
}

# -----------------------------
# SIDEBAR CONTROLS
# -----------------------------
st.sidebar.title("Interactive Resume Controls")
section = st.sidebar.selectbox(
    "Choose a section",
    ["Overview", "Skills", "Experience", "Projects", "Education"]
)

skill_categories = st.sidebar.multiselect(
    "Skill categories",
    options=sorted(skills_df["Category"].unique()),
    default=sorted(skills_df["Category"].unique())
)

min_proficiency = st.sidebar.slider(
    "Minimum proficiency",
    min_value=0,
    max_value=100,
    value=75,
    step=5
)

highlight = st.sidebar.selectbox(
    "Highlight a project / experience",
    list(project_details.keys())
)

show_summary = st.sidebar.checkbox("Show summary", value=True)
show_coursework = st.sidebar.checkbox("Show coursework", value=False)
show_chart = st.sidebar.checkbox("Show charts", value=True)

# -----------------------------
# HEADER
# -----------------------------
st.title(profile["name"])
st.subheader(profile["title"])
st.write(f"📍 {profile['location']}  ")
st.write(f"📞 {profile['phone']}  ")
st.write(f"✉️ {profile['email']}  ")
st.write(f"🔗 [LinkedIn]({profile['linkedin']})  ")
st.write(f"🗓️ {profile['availability']}")

if show_summary:
    st.info(profile["summary"])

col1, col2, col3 = st.columns(3)
col1.metric("Years of U of T Experience", "5+")
col2.metric("Highlighted Project", highlight)
col3.metric("Skill Areas", skills_df["Category"].nunique())

st.divider()

# -----------------------------
# CONTENT
# -----------------------------
if section == "Overview":
    st.markdown("### Featured Highlights")
    for bullet in project_details[highlight]:
        st.write(f"- {bullet}")

    if show_coursework:
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("#### MMA Coursework")
            for item in coursework["MMA Coursework"]:
                st.write(f"- {item}")
        with c2:
            st.markdown("#### UTM Coursework")
            for item in coursework["UTM Coursework"]:
                st.write(f"- {item}")

elif section == "Skills":
    st.markdown("### Skills Table")
    filtered_skills = skills_df[
        (skills_df["Category"].isin(skill_categories)) &
        (skills_df["Proficiency"] >= min_proficiency)
    ].sort_values(["Category", "Proficiency"], ascending=[True, False])

    st.dataframe(filtered_skills, use_container_width=True, hide_index=True)

    if show_chart and not filtered_skills.empty:
        st.markdown("### Skills Proficiency Chart")
        chart_df = filtered_skills.set_index("Skill")[["Proficiency"]]
        st.bar_chart(chart_df)

elif section == "Experience":
    st.markdown("### Experience Table")
    st.dataframe(experience_df, use_container_width=True, hide_index=True)

    if show_chart:
        st.markdown("### Impact Score by Experience")
        chart_df = experience_df.set_index("Role")[["Impact Score"]]
        st.bar_chart(chart_df)

elif section == "Projects":
    st.markdown(f"### {highlight}")
    for bullet in project_details[highlight]:
        st.write(f"- {bullet}")

    projects_only = experience_df[experience_df["Type"].isin(["Project", "Internship"])]
    if show_chart:
        st.markdown("### Project / Internship Impact")
        chart_df = projects_only.set_index("Role")[["Impact Score"]]
        st.bar_chart(chart_df)

elif section == "Education":
    st.markdown("### Education")
    st.table(education_df)

    if show_coursework:
        st.markdown("### Coursework")
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("#### MMA")
            st.write("\n".join([f"- {c}" for c in coursework["MMA Coursework"]]))
        with c2:
            st.markdown("#### UTM")
            st.write("\n".join([f"- {c}" for c in coursework["UTM Coursework"]]))

st.divider()
st.caption("Built with Streamlit as an interactive, personalized resume app.")
