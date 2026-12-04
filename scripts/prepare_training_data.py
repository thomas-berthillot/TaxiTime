import pandas as pd

COLUMNS = [
    "TaxiOut",
    "DayOfWeek",
    "DayofMonth",
    "Month",
    "Reporting_Airline",
    "FlightDate",
    "Dest",
    "Distance"
]

FILE = "data/processed/jfk_taxiout_2025.csv"

OUTPUT_FILE = "data/processed/jfk_taxiout_training_2025.csv"

df = pd.read_csv(FILE, usecols=COLUMNS + ["CRSDepTime"], low_memory=False)
df['TaxiOut'] = pd.to_numeric(df['TaxiOut'], errors='coerce')
df['DepHour'] = df['CRSDepTime'] // 100
df = df.drop(columns='CRSDepTime')

len1 = len(df)
columnsq = df.columns
isna = df.isna().sum()
print(f"Length : {len1}\nColumns Quantity : {columnsq}\n Number of NA value : {isna}\n\n Stats : {df["TaxiOut"].describe()}\n\n")

df.to_csv(OUTPUT_FILE, sep=',', encoding='utf-8', index=False, columns=COLUMNS + ["DepHour"])
df_check = pd.read_csv(OUTPUT_FILE)

len2 = len(df_check)
columnsq2 = df_check.columns
isna2 = df_check.isna().sum()
print(f"Length : {len2}\nColumns Quantity : {columnsq2}\n Number of NA value : {isna2}\n\n")
print(f"Is INT ? : {df_check["TaxiOut"].dtype}")

print("Same number of rows:", len1 == len2)
print("Same columns:", list(df.columns) == list(df_check.columns))
df_check.info()
print(df_check["DepHour"].value_counts().sort_index())
print("Same columns:", set(df.columns) == set(df_check.columns))