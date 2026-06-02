# graph/state.py

from typing import TypedDict


class CareerState(TypedDict):

    resume_text: str

    jd_text: str

    resume_analysis: dict

    jd_match_analysis: dict

    skill_gap_analysis: dict

    career_analysis: dict

    interview_analysis: dict