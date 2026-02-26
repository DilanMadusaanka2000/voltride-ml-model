from fastapi import FastAPI
from models.forecast_engine import get_location_predictions
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Vehicle Rental AI API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Vehicle Rental AI System is Running"}

# @app.get("/api/v1/forecast")
# def fetch_forecast():
#     try:
#         data = get_ai_predictions()
#         return {"status": "success", "forecast_data": data}
#     except Exception as e:
#         return {"status": "error", "message": str(e)}
    
@app.get("/api/v1/forecast/{location}")
def fetch_location_forecast(location: str):
    data = get_location_predictions(location)
    if data is None:
        return {"status": "error", "message": "Location not found"}
        
    return {
        "status": "success",
        "location": location,
        "forecast_data": data
    }