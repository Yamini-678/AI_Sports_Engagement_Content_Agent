from typing import Literal
from pydantic import BaseModel , Field

from typing import Literal

from pydantic import BaseModel, Field


class MCQ(BaseModel):
    type: Literal["mcq"] = "mcq"
    question: str

    options: list[str] = Field(
        min_length=4,
        max_length=4
    )
    correct_answer: str
    explanation: str


class TrueFalse(BaseModel):
    type: Literal["true_false"] = "true_false"

    statement: str
    answer: Literal["True", "False"]
    explanation: str


class Poll(BaseModel):
    type: Literal["poll"] = "poll"
    question: str

    options: list[str] = Field(
        min_length=2,
        max_length=5
    )


class FillBlank(BaseModel):
    type: Literal["fill_blank"] = "fill_blank"

    question: str
    answer: str
    explanation: str

class GuessNumber(BaseModel):
    type: Literal["guess_number"] = "guess_number"

    question: str
    answer: int
    hint: str

class GenerateRequest(BaseModel):

    sport: str
    topic: str
    content_type: Literal[
        "mcq",
        "true_false",
        "poll",
        "fill_blank",
        "guess_number",
    ]

    difficulty: Literal[
        "easy",
        "medium",
        "hard",
    ] = "medium"

    recent: bool = False


class GenerateResponse(BaseModel):

    status: str
    message: str
    item: dict | None = None
    sources: list[dict] = []