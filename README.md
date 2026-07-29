# Stock Data Downloader

A simple Python script that downloads historical stock price data using the `yfinance` library and saves it as a CSV file.

## Features

* Downloads historical market data from Yahoo Finance.
* Saves the data as a CSV file.
* Uses the ticker symbol provided by the user.

## Requirements

```bash
pip install yfinance
```

## Usage

Run the script:

```bash
python main.py
```

Enter a valid ticker symbol when prompted (case-sensitive), for example:

```
AAPL
```

The downloaded data will be saved in:

```
output/AAPL_data.csv
```

## Notes

* Make sure the `output` folder exists before running the script.
* Data is downloaded for the period **2024-01-01** to **2026-01-01**.
