from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from datetime import date
from fastapi.middleware.cors import CORSMiddleware

from scripts.predict import (
    predict_flight,
    airlines,
    destinations
)

app = FastAPI(
    title="TaxiTime API",
    description="Aircraft taxi-out time prediction API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://taxitime-zmwg.onrender.com"
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"]
)

class FlightRequest(BaseModel):
    flight_date: date
    hour: int = Field(ge=0, le=23)
    airline: str
    destination: str

@app.get("/options")
def get_options():
    return {
        "airlines": airlines,
        "destinations": destinations,
        "hours": list(range(24))
    }

@app.post("/predict")
def predict(request: FlightRequest):
    try:
        prediction = predict_flight(
            flight_date=request.flight_date.isoformat(),
            hour=request.hour,
            airline=request.airline,
            destination=request.destination
        )
    except (ValueError, KeyError) as error:
        raise HTTPException(status_code=400, detail=str(error))

    return {
        "taxiout_minutes": round(prediction, 2)
    }