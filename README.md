# TaxiTime

**Personal project — Machine Learning**

[Try It](https://taxitime-zmwg.onrender.com/)

TaxiTime is a personal project built to learn Machine Learning by predicting aircraft taxi-out times at John F. Kennedy International Airport (JFK).

The main goal was to understand and apply basic ML concepts in Python using libraries such as Pandas, SKLearn, Matplotlib.

## How it works

The model estimates the time between an aircraft leaving its gate and taking off, using information available before departure.

The project follows these steps:

1. **Data preparation:** Processed the 2025 BTS On-Time Performance dataset and selected flights departing from JFK.
2. **Data analysis:** Explored taxi-out distributions and differences across airlines, destinations, departure times and days.
3. **Feature engineering:** Added cyclical time features, one-hot encoding and a historical departure traffic indicator.
4. **Model training:** Compared a median baseline, Linear Regression and Random Forest.
5. **Evaluation:** Compared predictions using MAE, RMSE and R².
6. **Deployment:** Saved the final model with Joblib and made it accessible through a Python API and a simple web interface.

![Taxi-out distribution](taxiout_visuals/taxiout_hist1.png)
![Taxi-out boxplot](taxiout_visuals/taxiout_box1.png)

## Results

Models were evaluation was established using a chronological split: January–September 2025 for training and October–December 2025 for testing.

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Median baseline | 9.87 min | 15.35 min | -0.0468 |
| Linear Regression | **9.60 min** | **15.12 min** | -0.0155 |
| Random Forest | 10.20 min | 15.45 min | -0.0614 |

Linear Regression performed best, although the improvement over the baseline was small.
The final model was then retrained using the complete 2025 dataset.

## Project structure

```text
TaxiTime/
├── data/
│   └── processed/          # Processed JFK datasets
├── models/
│   └── taxitime_v1.joblib  # Trained model and preprocessing
├── scripts/
│   ├── prepare_bts.py      # BTS data extraction and filtering
│   ├── prepare_training_data.py
│   ├── check_data.py       # Data checks
│   ├── visualise_data.py   # Exploratory plots
│   ├── train_model_tests.py
│   ├── train_model_export.py
│   └── predict.py
├── taxiout_visuals/        # Matplotlib plots
├── website/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── api.py                  # FastAPI backend
├── requirements.txt
└── README.md
```

## Technologies

Python, Pandas, NumPy, Matplotlib, Scikit-learn, Joblib, FastAPI, HTML, CSS and JavaScript.

## Limitations

The current version uses only one year of data from JFK. It does not include information about weather, aircraft positions, runway assignments or real-time ground traffic.

`HourlyTraffic` is a historical departure-volume indicator, not a direct a real measurement.

The results show that feature quality and available data are important limitations of the current model.

## Future improvements

- Add historical data from previous years.
- Explore additional operational and weather features.
- Improve model evaluation and tuning.
- Test the approach on other airports.