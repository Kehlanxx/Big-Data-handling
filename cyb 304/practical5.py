# =========================================================
# CYB 304 - Practical 5
# Data Cleaning and Ingestion
# =========================================================

import pandas as pd

# Load dataset from API-generated CSV
data = pd.read_csv("datasets/api_users.csv")

print("Original Dataset:\n")
print(data.head())

# Introduce missing value for demonstration
data.loc[2, 'email'] = None

print("\n==============================")
print("Dataset With Missing Value")
print("==============================\n")

print(data.head())

print("\n==============================")
print("Checking Missing Values")
print("==============================\n")

print(data.isnull().sum())

# Remove missing values
cleaned_data = data.dropna()

print("\n==============================")
print("Cleaned Dataset")
print("==============================\n")

print(cleaned_data.head())

# Save cleaned dataset
cleaned_data.to_csv("datasets/cleaned.csv", index=False)

print("\nCleaned dataset saved successfully!")