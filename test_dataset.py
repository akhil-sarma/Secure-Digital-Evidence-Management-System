import pandas as pd

# Load dataset
data = pd.read_csv("ml_model/dataset/iris.data", header=None)

# Display first 5 rows
print(data.head())

# Dataset size
print("\nShape:", data.shape)

# Dataset information
print("\nInformation:")
print(data.info())

# Missing values
print("\nMissing Values:")
print(data.isnull().sum())

# Class distribution
print("\nClasses:")
print(data.iloc[:, -1].value_counts())

# Statistical summary
print("\nStatistics:")
print(data.describe())