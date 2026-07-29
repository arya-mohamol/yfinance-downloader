import yfinance as yf

name = input("Enter Symbol(case sensitive): ")



data = yf.download(name, start="2024-01-01", end="2026-01-01")


data.to_csv(f"output/{name}_data.csv")