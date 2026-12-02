
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Mutation Testing API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message": "Mutation Testing API is running"
    }

@app.get("/dashboard")
def dashboard():
    return {
        "total_tests": 120,
        "total_mutants": 85,
        "killed_mutants": 68,
        "mutation_score": 80
    }
