from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from explanation_service import generate_explanation

app = FastAPI()

# Allow CORS for the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ExplanationRequest(BaseModel):
    concept: str
    language: str

@app.post("/explain")
async def explain(request: ExplanationRequest):
    explanation = generate_explanation(request.concept, request.language)
    return {"explanation": explanation}
