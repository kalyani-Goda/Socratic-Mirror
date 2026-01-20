# main.py
from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional, List, Dict # <--- Added List, Dict
from agent import run_agent_chain
import uvicorn

app = FastAPI(title="CodeMentor AI Tutor")

class TutorRequest(BaseModel):
    problem_statement: Optional[str] = "" 
    user_query: str
    student_code: Optional[str] = ""
    error_message: Optional[str] = ""

@app.post("/tutor-chat")
async def tutor_chat(request: TutorRequest):
    response = run_agent_chain(
        problem_statement=request.problem_statement,
        user_query=request.user_query,
        student_code=request.student_code,
        error_message=request.error_message,
    )
    return {"response": response}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)