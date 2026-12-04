import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.preprocessing import OneHotEncoder
from sklearn.metrics import mean_squared_error
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyRegressor
from sklearn.metrics import r2_score

import scipy as sp

pd.set_option("display.max_rows", None)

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

masque = df["FlightDate"] < "2025-10-01"
train_df = df[masque].copy()
test_df = df[~masque].copy()

# same distance by dest airport
distance_lookup = (train_df.groupby("Dest")["Distance"].median().to_dict())

# create new category to know traffic in airport
flights_per_weekday_hour = (train_df.groupby(["DayOfWeek", "DepHour"]).size().rename("FlightsInTrainPeriod").reset_index())
days_per_weekday = (train_df.groupby("DayOfWeek")["FlightDate"].nunique().rename("NumberOfDays"))
flights_per_weekday_hour["NumberOfDays"] = (flights_per_weekday_hour["DayOfWeek"].map(days_per_weekday))
flights_per_weekday_hour["HourlyTraffic"] = (flights_per_weekday_hour["FlightsInTrainPeriod"] / flights_per_weekday_hour["NumberOfDays"])

# create category for train dataset
traffic_lookup = flights_per_weekday_hour[["DayOfWeek", "DepHour", "HourlyTraffic"]]
train_df = train_df.merge(traffic_lookup,on=["DayOfWeek", "DepHour"],how="left",validate="many_to_one")
test_df = test_df.merge(traffic_lookup,on=["DayOfWeek", "DepHour"],how="left",validate="many_to_one")

#set x for train valuer and y for result 
X_train = train_df[COLUMNS]
Y_train = train_df["TaxiOut"]
X_test = test_df[COLUMNS]
Y_test = test_df["TaxiOut"]

#transform alpha data using One Hot Encoding
preprocessor = ColumnTransformer(transformers=[("cat", OneHotEncoder(handle_unknown="ignore"), ALPHA_FEATURES)], remainder="passthrough")
X_train_processed = preprocessor.fit_transform(X_train)
X_test_processed = preprocessor.transform(X_test)

encoder = preprocessor.named_transformers_["cat"]
airlines = encoder.categories_[0].tolist()
destinations = encoder.categories_[1].tolist()

#training model dummy regressor
baseline = DummyRegressor(strategy="median")
baseline.fit(X_train_processed, Y_train)

#training model random forest
iloveforests = RandomForestRegressor(n_estimators=50,max_depth=12,min_samples_leaf=5,random_state=42,n_jobs=-1)
iloveforests.fit(X_train_processed, Y_train)

#training model linear regression
linear_model = LinearRegression()
linear_model.fit(X_train_processed, Y_train)

#prediction linear regression
pred_linear = linear_model.predict(X_test_processed)
mae_linear = mean_absolute_error(Y_test, pred_linear)
rmse_linear = np.sqrt(mean_squared_error(Y_test, pred_linear))
r2_linear = r2_score(Y_test, pred_linear)

#prediction baseline
pred_baseline = baseline.predict(X_test_processed)
mae_baseline = mean_absolute_error(Y_test, pred_baseline)
rmse_baseline = np.sqrt(mean_squared_error(Y_test, pred_baseline))
r2_baseline = r2_score(Y_test, pred_baseline)

#prediction Random Forest
pred_rf = iloveforests.predict(X_test_processed)
mae_rf = mean_absolute_error(Y_test, pred_rf)
rmse_rf = np.sqrt(mean_squared_error(Y_test, pred_rf))
r2_rf = r2_score(Y_test, pred_rf)

feature_names = preprocessor.get_feature_names_out()
coefficients = pd.Series(linear_model.coef_, index=feature_names)

print("\nBASELINE")
print(f"MAE:  {mae_baseline:.2f} min")
print(f"RMSE: {rmse_baseline:.2f} min")
print(f"R²:   {r2_baseline:.4f}")

print("\nLINEAR REGRESSION + HOURLY TRAFFIC")
print(f"MAE:  {mae_linear:.2f} min")
print(f"RMSE: {rmse_linear:.2f} min")
print(f"R²:   {r2_linear:.4f}")

print("\nRANDOM FOREST 2.0")
print(f"MAE:  {mae_rf:.2f} min")
print(f"RMSE: {rmse_rf:.2f} min")
print(f"R²:   {r2_rf:.4f}")