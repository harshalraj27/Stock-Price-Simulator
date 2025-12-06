import numpy as np
from config import *

def train_test_split(ticker, train_size=train_ratio, val_size=val_ratio):
    path = os.path.join(window_dir, f"{ticker}_windows.npz")
    data = np.load(path)
    X = data['X']
    y = data['y']
    N = len(X)
    train_end = int(N * train_size)
    val_end = int(N * (val_size+train_size))

    X_train, y_train = X[:train_end], y[:train_end]
    X_val, y_val = X[train_end:val_end], y[train_end:val_end]
    X_test, y_test = X[val_end:], y[val_end:]

    os.makedirs(split_dir, exist_ok=True)

    np.savez(os.path.join(split_dir, f"{ticker}_train.npz"), X=X_train, y=y_train)
    np.savez(os.path.join(split_dir, f"{ticker}_val.npz"), X=X_val, y=y_val)
    np.savez(os.path.join(split_dir, f"{ticker}_test.npz"), X=X_test, y=y_test)
