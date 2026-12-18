
from pathlib import Path
import pandas as pd

# Get the parent Dataset folder
main_folder = Path(__file__).resolve().parents[2]

# Dataset paths
train_path = main_folder / "KDDTrain+.txt"
test_path = main_folder / "KDDTest+.txt"

# Load datasets
train_data = pd.read_csv(train_path, header=None)
test_data = pd.read_csv(test_path, header=None)

print("NSL-KDD DATASET INFORMATION")

print("\nTraining dataset:")
print("Shape:", train_data.shape)

print("\nTesting dataset:")
print("Shape:", test_data.shape)

print("\nFirst five training records:")
print(train_data.head())

print("\nMissing values:")
print("Training:", train_data.isnull().sum().sum())
print("Testing:", test_data.isnull().sum().sum())