from fastapi.staticfiles import StaticFiles
from pathlib import Path
from fastapi.responses import FileResponse
from normalizer import normalize_question
from matcher import match_question
from loader import load_data
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
data = load_data()

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return FileResponse(frontend / "index.html")

@app.post("/chatbot")
def chat(request: ChatRequest):
    normalized_input = normalize_question(request.message)
    response = match_question(normalized_input, data)
    return response

frontend = Path(__file__).parent / "frontend"
app.mount("/static", StaticFiles(directory=frontend), name="static")



