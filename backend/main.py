from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
from backend.models import Vehicle, ImportCosts
from backend.calculator import calculate_import
from backend.market import find_similar_vehicles, calculate_market_statistics
from backend.opportunity import analyze_opportunity
from backend.database import init_database, save_analysis, get_analyses, clear_analyses
import json

init_database()

app = FastAPI(
    title="Vehicle Import Opportunity Analysis",
    version="1.0.0"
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
    return {
        "message": "Vehicle Import Opportunity Analysis API",
        "status": "running"
    }


@app.get("/vehicles")
def get_vehicles():
    file_path = Path(__file__).parent.parent / "data" / "origin_vehicles.json"
    
    with open(file_path, "r", encoding="utf-8") as file:
        vehicles = json.load(file)

    return vehicles


@app.post("/calculate")
def calculate(vehicle: Vehicle, costs: ImportCosts):
    return calculate_import(vehicle, costs)


@app.post("/market-comparison")
def market_comparison(vehicle: Vehicle):

    similar = find_similar_vehicles(vehicle)

    statistics = calculate_market_statistics(similar)

    return {
        "vehicle": vehicle,
        "comparables": similar,
        "statistics": statistics
    }


@app.post("/opportunity")
def opportunity(vehicle: Vehicle, costs: ImportCosts):

    result = analyze_opportunity(vehicle, costs)

    analysis_id = save_analysis(vehicle, result)

    result["analysis_id"] = analysis_id

    return result


@app.get("/analyses")
def analyses():
    return get_analyses()

@app.delete("/analyses")
def delete_analyses():
    clear_analyses()

    return {
        "message": "Analysis history cleared successfully"
    }