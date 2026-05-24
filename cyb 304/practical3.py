# =========================================================
# CYB 304 - Practical 3
# JSON Parsing from API
# =========================================================

import requests
import json

# API endpoint
url = "https://jsonplaceholder.typicode.com/users"

print("Connecting to API...\n")

# Fetch data from API
response = requests.get(url)

# Check if successful
if response.status_code == 200:

    # Convert response to JSON
    data = response.json()

    print("JSON Data Retrieved Successfully!\n")

    # Convert Python object back to formatted JSON string
    formatted_json = json.dumps(data, indent=4)

    # Display first portion
    print(formatted_json[:1000])

    print("\n==============================")
    print("Extracting Specific Fields")
    print("==============================\n")

    # Display selected fields
    for user in data[:5]:
        print(f"Name: {user['name']}")
        print(f"Email: {user['email']}")
        print(f"City: {user['address']['city']}")
        print("---------------------------")

else:
    print("Failed to retrieve JSON data.")