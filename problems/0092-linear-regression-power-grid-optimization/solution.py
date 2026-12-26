import math
import numpy as np

PI = 3.14159

def power_grid_forecast(consumption_data):
    # 1) Subtract the daily fluctuation (10 * sin(2π * i / 10)) from each data point.
    # 2) Perform linear regression on the detrended data.
    # 3) Predict day 15's base consumption.
    # 4) Add the day 15 fluctuation back.
    # 5) Round, then add a 5% safety margin (rounded up).
    # 6) Return the final integer.
    consumption_data = np.array(consumption_data)
    days = np.arange(1, 11, 1)
    trend = 10 * np.sin(2 * PI * days / 10)
    detrended = consumption_data - trend
    X = np.column_stack([days, np.ones(len(consumption_data))])
    w, b = np.linalg.solve(X.T @ X, X.T @ detrended)
    
    base_15 = w * 15 + b
    pred = base_15 + 10 * np.sin(2 * np.pi * 15 / 10)

    return math.ceil(round(pred) * 1.05)