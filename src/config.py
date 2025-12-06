import os

project_root = r"C:\Users\Harshal Raj\PycharmProjects\Stock Price Simulator"
raw_dir = os.path.join(project_root, 'data', 'raw')
sample_dir = os.path.join(project_root, "data", "sample")
model_input_dir = os.path.join(project_root, "data", "model_input")
window_dir = os.path.join(project_root, "data", "window_data")
split_dir = os.path.join(project_root, "data", "split_data")
window_size = 60
horizon = 1
target_col = 'LogReturn'

train_ratio = 0.75
val_ratio = 0.15
