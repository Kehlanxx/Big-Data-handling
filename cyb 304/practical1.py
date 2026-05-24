# =========================================================
# CYB 304 - Practical 1
# Data Collection from APIs
# =========================================================

# Import required libraries
import requests
import pandas as pd

# API endpoint
url = "https://jsonplaceholder.typicode.com/users"

print("Connecting to API...\n")

# Send GET request to the API
response = requests.get(url)

# Display status code
print(f"Status Code: {response.status_code}")

# Check if request was successful
if response.status_code == 200:

    # Convert JSON response to Python data
    data = response.json()

    print("\nData collected successfully!\n")

    # Convert data to DataFrame
    df = pd.DataFrame(data)

    # Display first 5 rows
    print(df.head())

    # Save data to CSV file
    df.to_csv("datasets/api_users.csv", index=False)

    print("\nData saved successfully as api_users.csv")

else:
    print("Failed to retrieve data from API.")