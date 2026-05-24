# =========================================================
# CYB 304 - Practical 4
# XML Parsing from API Data
# =========================================================

import requests
import xml.etree.ElementTree as ET

# API endpoint
url = "https://jsonplaceholder.typicode.com/users"

print("Connecting to API...\n")

# Fetch API data
response = requests.get(url)

if response.status_code == 200:

    users = response.json()

    print("API Data Retrieved Successfully!\n")

    # Create XML root
    root = ET.Element("users")

    # Convert JSON data to XML
    for user in users:

        user_element = ET.SubElement(root, "user")

        name = ET.SubElement(user_element, "name")
        name.text = user["name"]

        email = ET.SubElement(user_element, "email")
        email.text = user["email"]

        city = ET.SubElement(user_element, "city")
        city.text = user["address"]["city"]

    # Convert XML tree to string
    xml_data = ET.tostring(root, encoding='unicode')

    print("Generated XML Data:\n")
    print(xml_data[:1000])

    print("\n==============================")
    print("Parsing XML Data")
    print("==============================\n")

    # Parse XML data
    parsed_root = ET.fromstring(xml_data)

    # Display first 5 users
    for user in parsed_root.findall("user")[:5]:

        name = user.find("name").text
        email = user.find("email").text
        city = user.find("city").text

        print(f"Name: {name}")
        print(f"Email: {email}")
        print(f"City: {city}")
        print("---------------------------")

else:
    print("Failed to retrieve API data.")