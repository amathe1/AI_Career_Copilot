from pydantic import BaseModel


class SkillGapAnalysis(BaseModel):

    missing_skills: list[str]

    recommended_certifications: list[str]

    recommended_projects: list[str]

    learning_roadmap: list[str]