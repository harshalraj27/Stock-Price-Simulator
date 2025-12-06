import numpy as np
from config import *

def load_splits(ticker):
    def load_split(name):
        path = os.path.join(split_dir, f"{ticker}_{name}.npz")
        data = np.load(path)
        return data['X'], data['y']

    X_train, y_train = load_split("train")
    X_val, y_val = load_split("val")
    X_test, y_test = load_split("test")

    return X_train, y_train, X_val, y_val, X_test, y_test