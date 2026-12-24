from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from agent import ask
from llm import explain_answer

app = FastAPI()

class Question(BaseModel):
    question : str

@app.post("/ask")
def ask_question(body:Question):
    try:
        print(body)
        sql, columns, rows = ask(body.question)
    except RuntimeError as error:
        raise HTTPException(status_code=400, detail=str((error)))
    return {
        "answer": explain_answer(body.question, columns, rows),
        "sql" : sql,
        "columns": columns,
        "rows": rows
    }