import pandas as pd
from pandas.api.types import is_numeric_dtype

REQUIRED_COLUMNS = [
    "Open",
    "High",
    "Low",
    "Close",
    "Volume"
]

def validate_ohlcv(data: pd.DataFrame) -> list[str]:
    errors = []

    if data.empty:
        return ["Data Frame is empty"]

    missing_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column not in data.columns   
    ]

    if missing_columns:
        return [f"missing columns: {missing_columns}"]

    if not isinstance(data.index, pd.DatetimeIndex):
        errors.append("index must be DateTime")

    if data.index.has_duplicates:
        errors.append("Duplicate date detected")

    if not data.index.is_monotonic_increasing:
        errors.append("Dates are not sorted ascending")

    for column in  REQUIRED_COLUMNS:
        if not is_numeric_dtype(data[column]):
            errors.append(f"{column} must be numeric")

        if data[column].isna().any():
            errors.append(f"{column} contains missing values")

    if any(
        not is_numeric_dtype(data[column])
        or data[column].isna().any()
        for column in REQUIRED_COLUMNS
    ):
        return errors

    invalid_high = data["High"] < data[["Open","Close"]].max(axis=1)

    if invalid_high.any():
        errors.append("High is lower than Open or Close")

    invalid_low = data["Low"] > data[["Open","Close"]].min(axis=1)

    if invalid_low.any():
        errors.append("Low is higher than open or close")

    if (data["High"]<data["Low"]).any():
        errors.append("High is lower than Low")

    if(data["Volume"]<0).any():
        errors.append("Volume contains negative values")


    return errors