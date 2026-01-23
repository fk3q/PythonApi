from fastapi import FastAPI
from pydantic import BaseModel
from average import analyze_numbers

app = FastAPI()


class NumbersRequest(BaseModel):
    numbers: list


@app.post("/analyze")
def analyze(request: NumbersRequest):
    return analyze_numbers(request.numbers)
