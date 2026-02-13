import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.messages import SystemMessage,HumanMessage,AIMessage
from pydantic import BaseModel,Field


class Output(BaseModel):
    title:str=Field(description="title of the asked question")
    description:str=Field(description="description of the question")
    conclusion:str=Field(description="conclusion of the descriptuion")

class QuestionRequest(BaseModel):
    question: str
    context: str | None = None

class AnswerResponse(BaseModel):
    answer: list
    source: str | None = None

load_dotenv()
os.environ['GROQ_API_KEY']=os.getenv('GROQ_API_KEY')

model=init_chat_model("groq:llama-3.1-8b-instant")
m=model.with_structured_output(Output)
def answer(question:QuestionRequest)->AnswerResponse:
    result = m.invoke(question.question)

    return AnswerResponse(
        answer=[result.title,result.description,result.conclusion],
        source="LLM"
    )