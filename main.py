from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message" : "AI Engineering Journey Started"}


@app.get("/ask")
def ask(question: str):
    return{
        "question":question,
        "status":"received"
    }