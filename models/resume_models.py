# models/resume_models.py

from pydantic import BaseModel


class ResumeAnalysis(BaseModel):

    summary: str

    skills: list[str]

    strengths: list[str]

    weaknesses: list[str]

    recommendations: list[str]