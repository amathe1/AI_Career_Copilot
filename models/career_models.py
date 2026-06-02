from pydantic import BaseModel


class CareerRecommendation(BaseModel):

    career_paths: list[str]

    growth_opportunities: list[str]

    recommended_certifications: list[str]

    learning_roadmap: list[str]