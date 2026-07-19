from fastapi import FastAPI
from pydantic import BaseModel

from app.extractor import extract_data

app = FastAPI(
    title="Structured Data Extractor API",
    version="1.0.0"
)


class ExtractRequest(BaseModel):
    text: str


@app.get("/")
def home():
    return {
        "message": "Structured Data Extractor API is running."
    }


@app.post("/extract")
def extract(request: ExtractRequest):
    return extract_data(request.text)