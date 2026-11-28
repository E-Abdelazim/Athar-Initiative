# Lab 1: Get pictures from NASA's public REST API and print a summary.

import os
import requests
from dotenv import load_dotenv


class Picture:
    """Stores the data of one NASA picture."""

    def __init__(self, date, title, media_type):
        self.date = date
        self.title = title
        self.media_type = media_type

    def show(self):
        print(f"{self.date} | {self.title} ({self.media_type})")


# 1. Load the API key from the .env file
load_dotenv()
api_key = os.getenv("NASA_API_KEY")

# 2. Send a GET request to the API (ask for 5 random pictures)
url = "https://api.nasa.gov/planetary/apod"
response = requests.get(url, params={"api_key": api_key, "count": 5})

# 3. Parse the JSON response into a Python list of dictionaries
data = response.json()

# 4. Store each item in a Picture object
pictures = []
for item in data:
    pictures.append(Picture(item["date"], item["title"], item["media_type"]))

# 5. Print a formatted summary
print("===== NASA Pictures Summary =====")
for picture in pictures:
    picture.show()
print("=================================")
print(f"Total pictures: {len(pictures)}")
