import pandas as pd
import requests
import math
import time
from dotenv import load_dotenv
import os

load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")
TOP_N_CLOSEST = 10  # only check top 10 closest airports

# Haversine distance: distance on sphere (Earth: radius 6371 km) given latitude and longtitude of two points
def haversine(lat1, lon1, lat2, lon2):
    R = 6371  # km
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = math.sin(dlat/2)**2 + math.cos(lat1)*math.cos(lat2)*math.sin(dlon/2)**2
    c = 2*math.asin(math.sqrt(a))
    return R * c  # in km

# Distance Matrix API
def get_driving_distance(origin, destination):
    url = "https://maps.googleapis.com/maps/api/distancematrix/json"
    params = {
        "origins": f"{origin[0]},{origin[1]}",
        "destinations": f"{destination[0]},{destination[1]}",
        "mode": "driving",
        "units": "imperial",
        "key": GOOGLE_API_KEY
    }
    resp = requests.get(url, params=params).json()

    if resp["status"] == "OK":
        elem = resp["rows"][0]["elements"][0]
        if elem["status"] == "OK":
            return elem["distance"]["value"] * 0.000621371  # meters → miles
    return None

# Find closest airport by driving distance
def closest_airport(visitor_lat, visitor_lon, airport_df):

    airport_df["haversine_km"] = airport_df.apply(
        lambda row: haversine(visitor_lat, visitor_lon, row["Latitude"], row["Longitude"]),
        axis=1
    )
    # Top N closest by straight-line
    top_airports = airport_df.nsmallest(TOP_N_CLOSEST, "haversine_km")
    
    shortest_distance = float("inf")
    best_airport = None
    
    for _, airport in top_airports.iterrows():
        dist = get_driving_distance(
            (visitor_lat, visitor_lon),
            (airport["Latitude"], airport["Longitude"])
        )
        time.sleep(0.2)  # rate-limit
        if dist and dist < shortest_distance:
            shortest_distance = dist
            best_airport = {
                "Airport Name": airport["Airport Name"],
                "City": airport["City"],
                "State": airport["ST"],
                "Enplanements": airport["CY 24 Enplanements"],
                "Driving Distance (miles)": dist
            }
    return best_airport

df_airports = pd.read_csv("airports_with_latlon.csv")
visitor_center = {"Lat": 37.20006544787742, "Lon": -112.98700801248012}
result = closest_airport(visitor_center["Lat"], visitor_center["Lon"], df_airports)
print(result)