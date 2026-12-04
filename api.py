from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from datetime import date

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