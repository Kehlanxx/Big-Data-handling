# =========================================================
# CYB 304 - Practical 2
# CSV File Handling
# =========================================================

# Import pandas
import pandas as pd

# Load CSV file
data = pd.read_csv("datasets/api_users.csv")

print("CSV File Loaded Successfully!\n")

# Display first 5 rows
print(data.head())

print("\n==============================")
print("Dataset Information")
print("==============================\n")

# Display dataset information
print(data.info())

print("\n==============================")
print("Statistical Summary")
print("==============================\n")

# Display statistical summary
print(data.describe())