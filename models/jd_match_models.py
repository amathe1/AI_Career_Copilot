from pydantic import BaseModel


class JDMatchAnalysis(BaseModel):

    match_score: int

    matched_skills: list[str]

    missing_skills: list[str]

    recommendations: list[str]