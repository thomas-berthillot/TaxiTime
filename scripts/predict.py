from pathlib import Path
import pandas as pd
import numpy as np
import joblib as jl

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "models" / "taxitime_v1.joblib"

model_bundle = jl.load(MODEL_PATH)
# model
model = model_bundle["model"]
preprocessor = model_bundle["preprocessor"]
traffic_lookup = model_bundle["traffic_lookup"]
distance_lookup = model_bundle["distance_lookup"]
COLUMNS = model_bundle["columns"]
airlines = model_bundle["airlines"]
destinations = model_bundle["destinations"]

def predict_flight(flight_date, hour, airline, destination):

        #getting time : hour, day, month
        flight_date = pd.to_datetime(flight_date, format="%Y-%m-%d", errors="raise")
        weekday = flight_date.isoweekday()
        day_of_month = flight_date.day
        month = flight_date.month
        if not isinstance(hour, int) or not 0 <= hour <= 23:
            raise ValueError("Hour must be an integer between 0 and 23.")
        if airline not in airlines:
            raise ValueError(f"Unknown airline: {airline}")
        if destination not in destinations:
            raise ValueError(f"Unknown destination: {destination}")

        #calculating circular time
        features = {
            "DepHour_sin": np.sin(2 * np.pi * hour / 24),
            "DepHour_cos": np.cos(2 * np.pi * hour / 24),

            "DayOfWeek_sin": np.sin(2 * np.pi * weekday / 7),
            "DayOfWeek_cos": np.cos(2 * np.pi * weekday / 7),

            "DayofMonth": day_of_month,

            "Month_sin": np.sin(2 * np.pi * month / 12),
            "Month_cos": np.cos(2 * np.pi * month / 12)
        }

        #finding distance
        distance = distance_lookup[destination]
        features["Distance"] = distance

        #finding traffic
        traffic_match = traffic_lookup.loc[(traffic_lookup["DayOfWeek"] == weekday) & (traffic_lookup["DepHour"] == hour),"HourlyTraffic"]
        if traffic_match.empty:
            hourly_traffic = 0.0
        else:
            hourly_traffic = float(traffic_match.iloc[0])

        features["HourlyTraffic"] = hourly_traffic

        # adding airline and dest
        features["Reporting_Airline"] = airline
        features["Dest"] = destination
        flight_df = pd.DataFrame([features], columns=COLUMNS)

        #predict
        processed_flight = preprocessor.transform(flight_df)
        prediction = model.predict(processed_flight)
        return float(prediction[0])

if __name__ == "__main__":
    result = predict_flight(
        flight_date="2026-12-02",
        hour=19,
        airline="DL",
        destination="LAX"
    )

    print(f"Estimated TaxiOut: {result:.2f} minutes")