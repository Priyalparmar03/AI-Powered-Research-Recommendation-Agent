import streamlit as st

from agents.research_agent import ResearchAgent
from agents.challenge_agent import ChallengeAgent
from agents.recommendation_agent import (
    RecommendationAgent
)
from agents.pitch_agent import PitchAgent

from services.report_generator import (
    ReportGenerator
)

import streamlit as st

st.title("AI Company Intelligence Agent")
st.write("Application started")

st.set_page_config(
    page_title="AI Company Intelligence Agent",
    layout="wide"
)

st.title(
    "AI-Powered Research & Recommendation Agent"
)

company_name = st.text_input(
    "Enter Company Name",
    placeholder="Adani Realty"
)

if st.button("Generate Intelligence Report"):

    with st.spinner("Researching Company..."):

        research = ResearchAgent.run(
            company_name
        )

    with st.spinner("Analyzing Challenges..."):

        challenges = ChallengeAgent.run(
            research
        )

    with st.spinner("Generating Recommendations..."):

        recommendations = (
            RecommendationAgent.run(
                company_name,
                challenges
            )
        )

    with st.spinner("Preparing CEO Pitch..."):

        pitch = PitchAgent.run(
            company_name,
            research,
            challenges,
            recommendations
        )

    report_path = (
        ReportGenerator.save_report(
            company_name,
            research,
            challenges,
            recommendations,
            pitch
        )
    )

    tab1, tab2, tab3, tab4 = st.tabs([
        "Research",
        "Challenges",
        "AI Opportunities",
        "CEO Pitch"
    ])

    with tab1:
        st.markdown(research)

    with tab2:
        st.markdown(challenges)

    with tab3:
        st.markdown(recommendations)

    with tab4:
        st.markdown(pitch)

    st.success(
        f"Report saved at {report_path}"
    )