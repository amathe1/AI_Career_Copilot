from pydantic import BaseModel


class InterviewQuestion(BaseModel):

    question: str

    difficulty: str

    category: str


class MockInterview(BaseModel):

    questions: list[InterviewQuestion]

    focus_areas: list[str]

    preparation_tips: list[str]