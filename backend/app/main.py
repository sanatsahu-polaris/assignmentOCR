from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

from app.database import engine, Base
from app.api import endpoints

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Polaris AI Assignment Evaluation Platform API",
    description="API for evaluating mathematical, data science, and theory assignments.",
    version="0.1.0"
)

# Enable CORS for MVP frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(endpoints.router, prefix="/api/v1")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Polaris AI Assignment Evaluation API"}
