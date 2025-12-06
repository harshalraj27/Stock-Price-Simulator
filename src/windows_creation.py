import pandas as pd
import numpy as np
from config import *

def windows_creation(tickers, window_size=window_size, horizon=horizon, target_col=target_col):
    for ticker in tickers:
        df = pd.read_csv(os.path.join(model_input_dir, f"{ticker}.csv"))
        if target_col=='Close':
            df.drop(['LogReturn'], axis=1, inplace=True)
        elif target_col=='LogReturn':
            df.drop(['Close'], axis=1, inplace=True)
        else:
            print('Please enter a valid target column. "target_col" must be "Close" or "LogReturn"')
            return
        df_x = df.drop(target_col, axis=1)
        df_y = df[target_col]
        X, y = [], []
        for i in range(len(df)-window_size-horizon+1):
            X.append(df_x.iloc[i:i+window_size].values)
            y.append(df_y.iloc[i + window_size + horizon - 1])
        X, y = np.array(X), np.array(y)
        os.makedirs(window_dir, exist_ok=True)
        np.savez(os.path.join(window_dir, f"{ticker}_windows.npz"), X=X, y=y)


