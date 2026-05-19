from fastapi import FastAPI
from pydantic import BaseModel

from app.rag_pipeline import get_qa_chain

app = FastAPI()

qa_chain = get_qa_chain()


class QueryRequest(BaseModel):
    question: str


@app.post("/ask")
async def ask_question(request: QueryRequest):

    response = qa_chain.run(request.question)

    return {
        "question": request.question,
        "answer": response
    }