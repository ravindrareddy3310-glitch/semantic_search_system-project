from fastapi import FastAPI
from model import search

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Semantic Search API running"}

@app.get("/search")
def get_answer(q: str):
    result = search(q)
    return {"query": q, "result": result}