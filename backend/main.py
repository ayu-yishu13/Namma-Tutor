from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .models import AskRequest, AskResponse
from .agent import run_agent

app = FastAPI(
    title="Namma Tutor – Backend",
    version="1.0.0",
    docs_url="/docs",        # Ensure Swagger enabled
    redoc_url="/redoc"       # Optionally enable ReDoc
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Namma Tutor API Running 🔥"}

@app.post("/ask", response_model=AskResponse)
async def ask_namma_tutor(req: AskRequest):
    resp = run_agent(req)
    return resp
