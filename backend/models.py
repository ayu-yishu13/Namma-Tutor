# backend/models.py
from pydantic import BaseModel
from typing import Optional, List

class AskRequest(BaseModel):
    message: str                       # user input text
    stage: Optional[str] = None        # chatbot stage
    language: Optional[str] = None     # English / Hindi / Kannada
    subject: Optional[str] = None      # Physics / Chemistry / Coding
    topic: Optional[str] = None        # Newton law / for loop etc
    level: Optional[str] = None        # 8th / 10th / PUC / 1st year
    quiz_correct_answer: Optional[str] = None

class Message(BaseModel):
    sender: str
    text: str

class AskResponse(BaseModel):
    messages: List[Message]
    next_stage: str
