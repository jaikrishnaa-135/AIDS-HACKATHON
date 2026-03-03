from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from agents.literature_search import literature_search
from agents.paper_analysis import analyze_papers
from agents.gap_detection import detect_gaps
from utils.scoring import (
    calculate_frequency,
    calculate_novelty,
    calculate_confidence,
)

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class TopicRequest(BaseModel):
    topic: str

@app.get("/")
def home():
    return {"message": "ResearchMind AI backend running 🚀"}
@app.post("/analyze")
def analyze_topic(request: TopicRequest):

    
    papers = literature_search(request.topic)


    structured = analyze_papers(papers)

    method_freq = calculate_frequency(structured, "methodology")
    dataset_freq = calculate_frequency(structured, "dataset_used")

    novelty_score = calculate_novelty(
        method_freq, dataset_freq, structured
    )

    confidence_score = calculate_confidence(len(structured))

    gaps = detect_gaps(structured)

    return {
        "structured_analysis": structured,
        "novelty_score": novelty_score,
        "confidence_score": confidence_score,
        "identified_gaps": gaps,
    }