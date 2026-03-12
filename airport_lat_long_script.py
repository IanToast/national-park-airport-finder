import pandas as pd
import requests
import time
from dotenv import load_dotenv
import os

load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")
CSV_FILE = "airports.csv"

df = pd.read_csv(CSV_FILE)

latitudes = []
longitudes = []

df["CY 24 Enplanements"] = (
    df["CY 24 Enplanements"]
      .astype(str)
      .str.replace(",", "")
      .str.strip()
      .replace("nan", "0")  # replace strings "nan" with 0
      .astype(int)
)


for _, row in df.iterrows():
    if int(row["CY 24 Enplanements"]) < 100000:
        latitudes.append(None)
        longitudes.append(None)
    else:
        address = f"{row['Airport Name']}, {row['City']}, {row['ST']}"
        url = "https://maps.googleapis.com/maps/api/geocode/json"
        params = {"address": address, "key": GOOGLE_API_KEY}
        response = requests.get(url, params=params).json()
        if response["status"] == "OK":
            loc = response["results"][0]["geometry"]["location"]
            latitudes.append(loc["lat"])
            longitudes.append(loc["lng"])
        else:
            latitudes.append(None)
            longitudes.append(None)
        time.sleep(0.2)  # to avoid rate limits
    print(f"Processed {row['Airport Name']}")
    

df["Latitude"] = latitudes
df["Longitude"] = longitudes
df.to_csv("airports_with_latlon.csv", index=False)