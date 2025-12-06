import pandas as pd
import os

def load_sample(ticker, sample_dir) -> pd.DataFrame:
    path = os.path.join(sample_dir, f"{ticker}_sample.csv")
    df = pd.read_csv(path, parse_dates=['Date'])
    df = df.sort_values('Date').reset_index(drop=True)
    return df
