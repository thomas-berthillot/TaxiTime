import pandas as pd
import numpy as np
import sklearn as sl
import joblib as jl
from pathlib import Path
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer

import scipy as sp

COLUMNS = [
    "DepHour_sin",
    "DepHour_cos",
    "DayOfWeek_sin",
    "DayOfWeek_cos",
    "DayofMonth",
    "Month_sin",
    "Month_cos",
    "Reporting_Airline",
    "Dest",
    "Distance",
    "HourlyTraffic"
]

ALPHA_FEATURES = [
    "Reporting_Airline",
    "Dest"
]

df = pd.read_csv("data/processed/jfk_taxiout_training_2025.csv")
df["FlightDate"] = pd.to_datetime(df["FlightDate"])

#setting up loop time
df["DepHour_sin"] = np.sin(2 * np.pi * df["DepHour"] / 24)
df["DepHour_cos"] = np.cos(2 * np.pi * df["DepHour"] / 24)
df["DayOfWeek_sin"] = np.sin(2 * np.pi * df["DayOfWeek"] / 7)
df["DayOfWeek_cos"] = np.cos(2 * np.pi * df["DayOfWeek"] / 7)
df["Month_sin"] = np.sin(2 * np.pi * df["Month"] / 12)
df["Month_cos"] = np.cos(2 * np.pi * df["Month"] / 12)

train_df = df.copy()

# group airports by distance
distance_lookup = (train_df.groupby("Dest")["Distance"].median().to_dict())

# create new category to know traffic in airport
flights_per_weekday_hour = (train_df.groupby(["DayOfWeek", "DepHour"]).size().rename("FlightsInTrainPeriod").reset_index())
days_per_weekday = (train_df.groupby("DayOfWeek")["FlightDate"].nunique().rename("NumberOfDays"))
flights_per_weekday_hour["NumberOfDays"] = (flights_per_weekday_hour["DayOfWeek"].map(days_per_weekday))
flights_per_weekday_hour["HourlyTraffic"] = (flights_per_weekday_hour["FlightsInTrainPeriod"] / flights_per_weekday_hour["NumberOfDays"])

# create category for train dataset
traffic_lookup = flights_per_weekday_hour[["DayOfWeek", "DepHour", "HourlyTraffic"]]
train_df = train_df.merge(traffic_lookup,on=["DayOfWeek", "DepHour"],how="left",validate="many_to_one")

#set x for train valuer and y for result 
X_train = train_df[COLUMNS]
Y_train = train_df["TaxiOut"]

#transform alpha data using One Hot Encoding
preprocessor = ColumnTransformer(transformers=[("cat", OneHotEncoder(handle_unknown="ignore"), ALPHA_FEATURES)], remainder="passthrough")
X_train_processed = preprocessor.fit_transform(X_train)

encoder = preprocessor.named_transformers_["cat"]
airlines = encoder.categories_[0].tolist()
destinations = encoder.categories_[1].tolist()
#training model linear regression
linear_model = LinearRegression()
linear_model.fit(X_train_processed, Y_train)

feature_names = preprocessor.get_feature_names_out()
coefficients = pd.Series(linear_model.coef_, index=feature_names)

# creating dictionary for export
model_bundle = {
    "model": linear_model,
    "preprocessor": preprocessor,
    "traffic_lookup": traffic_lookup,
    "distance_lookup": distance_lookup,
    "columns": COLUMNS,
    "categorical_features": ALPHA_FEATURES,
    "airlines": airlines,
    "destinations": destinations,
    "versions": {
        "scikit_learn": sl.__version__,
        "numpy": np.__version__,
        "pandas": pd.__version__,
        "scipy": sp.__version__,
        "joblib": jl.__version__
    }
}

#saving linear regression model
model_directory = Path("models")
model_directory.mkdir(parents=True, exist_ok=True)
model_path = model_directory / "taxitime_v1.joblib"
saved_files = jl.dump(model_bundle, model_path)
print("\nModel saved:", saved_files[0])
print("Raw features:", X_train.shape)
print("Processed features:", X_train_processed.shape)