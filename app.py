from fastapi import FastAPI

from model import AnswerResponse, QuestionRequest, answer
ap = FastAPI()



@ap.post("/ask", response_model=AnswerResponse)
def ask_question(req: QuestionRequest):
    return answer(req)