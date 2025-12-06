import pandas as pd
from sklearn.preprocessing import StandardScaler
import numpy as np

from config import *
from load_data import load_sample

tickers = ["AAPL", "GOOG", "MSFT", "NVDA", "TSLA"]
def load_trimmed_data(ticker):
    df = load_sample(ticker, sample_dir=sample_dir)
    df.sort_values("Date", inplace=True)
    df = df[df["Date"] >= '2019-01-01'].reset_index(drop=True)
    df.drop(['Date'], axis=1, inplace=True)
    return df

def clean_data(df):
    df = df.astype(float)
    cols = ['Close', 'LogReturn', 'SMA_10','SMA_50', 'Volatility_10', 'Momentum_10']
    all_cols = set(cols).issubset(df.columns)
    if not all_cols:
        return
    df = df.drop_duplicates()

    df = df.replace([np.inf, -np.inf], np.nan).dropna()
    return df

def scale_data(df):
    scaler = StandardScaler()
    scaled = scaler.fit_transform(df)
    df = pd.DataFrame(scaled, columns=df.columns)
    return df

def save_sample(df, ticker):
    os.makedirs(model_input_dir, exist_ok=True)
    out_path = os.path.join(model_input_dir, f"{ticker}.csv")
    df.to_csv(out_path, index=False)
    print(f"Saved {ticker} → {out_path}")


