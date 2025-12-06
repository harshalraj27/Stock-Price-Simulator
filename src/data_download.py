import yfinance as yf
from config import *
import pandas as pd
import numpy as np
import os

def download_and_generate(tickers):
    data = yf.download(tickers, start='2015-09-01', end='2025-09-01', auto_adjust=True)
    dfs = {ticker: data.xs(ticker, axis=1, level=1).copy() for ticker in tickers}

    os.makedirs(raw_dir, exist_ok=True)
    for ticker, df in dfs.items():
        df.to_csv(os.path.join(raw_dir, f"{ticker}.csv"))

    dfs = sample_data(dfs)
    dfs = feature_generation(dfs)

    for ticker, df in dfs.items():
        save_sample(df, ticker)

def sample_data(dfs):
    for ticker, df in dfs.items():
        df.index = pd.to_datetime(df.index)
        df.ffill(inplace=True)
        df.dropna(inplace=True)

        df['Return'] = df['Close'].pct_change()
        df['LogReturn'] = np.log(df['Close'] / df['Close'].shift(1))
        df.dropna(inplace=True)

        df.drop(['High', 'Low', 'Open', 'Volume', 'Return'], axis=1, inplace=True)
        dfs[ticker] = df
    return dfs

def feature_generation(dfs):
    for ticker, df in dfs.items():
        df['SMA_10'] = df['Close'].rolling(10, min_periods=1).mean()
        df['SMA_50'] = df['Close'].rolling(50, min_periods=1).mean()
        df['Volatility_10'] = df['LogReturn'].rolling(10, min_periods=1).std()

        df['Momentum_10'] = df['Close'] - df['Close'].shift(10)
        df['Momentum_10'] = df['Momentum_10'].fillna(df['Close'].diff().fillna(0))

        df.bfill(inplace=True)
        dfs[ticker] = df
    return dfs

def save_sample(df, ticker):
    os.makedirs(sample_dir, exist_ok=True)
    df.to_csv(os.path.join(sample_dir, f"{ticker}.csv"))
