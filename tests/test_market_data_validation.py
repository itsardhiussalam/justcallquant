
import pandas as pd

from justcallquant.validation import validate_ohlcv


def create_valid_data():
    dates = pd.to_datetime([
        "2026-12-01",
        "2026-12-02",
        "2026-12-03",
    ])

    return pd.DataFrame(
        {
            "Open": [100.0, 105.0, 103.0],
            "High": [110.0, 108.0, 107.0],
            "Low": [95.0, 101.0, 100.0],
            "Close": [108.0, 103.0, 106.0],
            "Volume": [1000000, 1200000, 900000],
        },
        index=dates,
    )


def test_valid_data_returns_no_errors():
    data = create_valid_data()

    errors = validate_ohlcv(data)

    assert errors == []


def test_negative_volume_is_invalid():
    data = create_valid_data()
    data.loc[data.index[0], "Volume"] = -100

    errors = validate_ohlcv(data)

    assert "Volume contains negative values" in errors


def test_missing_value_is_invalid():
    data = create_valid_data()
    data.loc[data.index[0], "Close"] = None

    errors = validate_ohlcv(data)

    assert "Close contains missing values" in errors


def test_invalid_high_is_detected():
    data = create_valid_data()
    data.loc[data.index[0], "High"] = 90

    errors = validate_ohlcv(data)

    assert "High is lower than Open or Close" in errors
