import sys
import json
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(
    __file__
).resolve().parent.parent

sys.path.append(
    str(PROJECT_ROOT)
)

import pandas as pd
import streamlit as st

from parser.parser_factory import (
    parse_document
)

from graph.workflow import (
    career_graph
)

from observability.workflow_metrics import (
    workflow_metrics
)

from cache.redis_client import (
    get_cache,
    set_cache
)

from config.settings import (
    settings
)

from utils.cache_utils import (
    generate_cache_key
)


st.set_page_config(
    page_title="AI Career Mentor",
    page_icon="🚀",
    layout="wide"
)

st.title(
    "🚀 AI Career Mentor & Resume Copilot"
)

st.caption(
    "Multi-Agent AI Career Coaching Platform powered by LangGraph, OpenAI, ChromaDB, Redis and Streamlit"
)

st.markdown("---")

uploaded_resume = st.file_uploader(
    "📄 Upload Resume",
    type=["pdf", "docx"]
)

jd_text = st.text_area(
    "📋 Paste Job Description",
    height=250
)

analyze_button = st.button(
    "Analyze Resume"
)

if analyze_button:

    if uploaded_resume is None:

        st.error(
            "Please upload a resume."
        )

        st.stop()

    if not jd_text.strip():

        st.error(
            "Please provide a Job Description."
        )

        st.stop()

    temp_file = (
        f"temp_{uploaded_resume.name}"
    )

    with open(
        temp_file,
        "wb"
    ) as f:

        f.write(
            uploaded_resume.getbuffer()
        )

    resume_doc = parse_document(
        temp_file
    )

    resume_text = resume_doc[
        "content"
    ]

    cache_key = generate_cache_key(
        resume_text,
        jd_text
    )

    cache_hit = False

    cached_data = get_cache(
        cache_key
    )

    if cached_data:

        cache_hit = True

        st.success(
            "🟢 Cache Hit - Results loaded from Redis"
        )

        result = cached_data[
            "result"
        ]

        cache_created_at = cached_data[
            "created_at"
        ]

        st.caption(
            f"Cached On: {cache_created_at}"
        )

    else:
        workflow_metrics["agents"] = []

        st.warning(
            "🟠 Cache Miss - Running AI Agents"
        )

        state = {

            "resume_text":
                resume_text,

            "jd_text":
                jd_text,

            "resume_analysis": {},

            "jd_match_analysis": {},

            "skill_gap_analysis": {},

            "career_analysis": {},

            "interview_analysis": {}
        }

        with st.spinner(
            "Running AI Agents..."
        ):

            result = career_graph.invoke(
                state
            )

        cache_payload = {

            "created_at":
                datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),

            "result":
                result
        }

        set_cache(
            cache_key,
            cache_payload,
            ttl=settings.CACHE_TTL
        )

        st.success(
            "Analysis Complete & Cached"
        )

    resume_analysis = result[
        "resume_analysis"
    ]

    jd_match = result[
        "jd_match_analysis"
    ]

    skill_gap = result[
        "skill_gap_analysis"
    ]

    career = result[
        "career_analysis"
    ]

    interview = result[
        "interview_analysis"
    ]

    if cache_hit:

        total_cost = 0

        total_tokens = 0

        total_latency = 0

    else:

        total_cost = sum(
        metric["cost"]
        for metric in workflow_metrics["agents"]
        )

        total_tokens = sum(
        metric["total_tokens"]
        for metric in workflow_metrics["agents"]
        )

        total_latency = sum(
        metric["latency"]
        for metric in workflow_metrics["agents"]
        )

    st.markdown("---")

    st.subheader(
        "📊 Executive Dashboard"
    )

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:

        st.metric(
            "JD Match Score",
            f"{jd_match['match_score']}%"
        )

    with col2:

        st.metric(
            "Total Tokens",
            f"{total_tokens:,}"
        )

    with col3:

        st.metric(
            "Total Cost",
            f"${total_cost:.4f}"
        )

    with col4:

        st.metric(
            "Latency",
            f"{total_latency:.2f}s"
        )

    with col5:

        st.metric(
        "Source",
        "Redis" if cache_hit else "OpenAI"
        )
    st.markdown("---")

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([

        "📄 Resume Analysis",

        "🎯 JD Match",

        "📚 Skill Gap",

        "🚀 Career",

        "🎤 Interview",

        "📈 Metrics"
    ])

    with tab1:

        st.subheader(
            "Professional Summary"
        )

        st.write(
            resume_analysis["summary"]
        )

        st.subheader(
            "Skills"
        )

        st.write(
            ", ".join(
                resume_analysis["skills"]
            )
        )

        col1, col2 = st.columns(2)

        with col1:

            st.subheader(
                "Strengths"
            )

            for item in resume_analysis[
                "strengths"
            ]:

                st.success(item)

        with col2:

            st.subheader(
                "Areas of Improvement"
            )

            for item in resume_analysis[
                "weaknesses"
            ]:

                st.warning(item)

        st.subheader(
            "Recommendations"
        )

        for item in resume_analysis[
            "recommendations"
        ]:

            st.info(item)

    with tab2:

        st.progress(
            jd_match["match_score"] / 100
        )

        col1, col2 = st.columns(2)

        with col1:

            st.subheader(
                "Matched Skills"
            )

            for skill in jd_match[
                "matched_skills"
            ]:

                st.success(skill)

        with col2:

            st.subheader(
                "Missing Skills"
            )

            for skill in jd_match[
                "missing_skills"
            ]:

                st.error(skill)

    with tab3:

        for skill in skill_gap[
            "missing_skills"
        ]:

            st.error(skill)

        st.subheader(
            "Recommended Certifications"
        )

        for cert in skill_gap[
            "recommended_certifications"
        ]:

            st.success(cert)

    with tab4:

        for path in career[
            "career_paths"
        ]:

            st.success(path)

    with tab5:

        interview_df = pd.DataFrame(
            interview["questions"]
        )

        st.dataframe(
            interview_df,
            use_container_width=True
        )

    with tab6:

        if cache_hit:

            metrics_df = pd.DataFrame([
             {
                "agent_name":
                "redis_cache",

                "input_tokens":
                    0,

                "output_tokens":
                    0,

                "total_tokens":
                    0,

                "cost":
                    0,

                "latency":
                    0
             }
            ])

        else:

            metrics_df = pd.DataFrame(
            workflow_metrics["agents"]
            )

        st.dataframe(
            metrics_df,
            use_container_width=True
        )