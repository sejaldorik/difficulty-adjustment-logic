from fastapi import FastAPI
from pydantic import BaseModel

from logic import get_next_difficulty

app = FastAPI()


class ScoreRequest(BaseModel):
    scores: list[int]


@app.post("/difficulty")
def predict_difficulty(data: ScoreRequest):

    difficulty = get_next_difficulty(data.scores)

    return {
        "next_difficulty": difficulty
    }