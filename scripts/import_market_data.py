from datetime import datetime,timezone
from pathlib import Path
import yfinance as yf


def import_stock_data(symbol: str):
    ticker = yf.Ticker(symbol)

    data = ticker.history(
        period="1mo",
        interval="1d",
        auto_adjust=False,
    )

    return data

def save_raw_data(data, symbol:str):
    output_dir = Path("data/raw/yfinance")
    output_dir.mkdir(parents=True,exist_ok=True)

    timestamp = datetime.now(timezone.utc).strftime(
        "%Y%m%dT%H%M%Sz"
    )

    filename = f"{symbol}_1d_{timestamp}.csv"
    output_path =  output_dir/filename
    data.to_csv(output_path, index_label="Date")
    print(f"Raw data Saved: {output_path}")


def main():
    symbol = "NVDA"

    data = import_stock_data(symbol)

    print(data.head())
    print("\n Data shape: ", data.shape)
    print("\n Columns: ",data.columns.tolist())

    save_raw_data(data,symbol)
if __name__ == "__main__":
    main()