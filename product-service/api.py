
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import json
import os

app = FastAPI(title="Mutation Testing API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Find mutation report in the project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORT_FILE = os.path.join(BASE_DIR, "mutation_report.json")


@app.get("/")
def home():
    return {
        "message": "Mutation Testing API is running"
    }


@app.get("/dashboard")
def dashboard():
    if not os.path.exists(REPORT_FILE):
        return {
            "error": "Mutation report not found"
        }

    with open(REPORT_FILE, "r") as file:
        report = json.load(file)

    return report
