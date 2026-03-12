# National Park Airport Finder

Finds the closest commercial airport to a given latitude and longitude 
using the Google Maps Distance Matrix API.

## Overview
Driving distance is used instead of straight-line distance for more accurate 
results. Visitor center coordinates were manually identified using Google Maps 
for all 63 US National Parks, selecting the primary visitor center where 
multiple exist.

## Tech Stack
- Python
- Google Maps Distance Matrix API
- Pandas

## Setup
1. Clone the repo
2. Create a `.env` file with your API key:
   GOOGLE_MAPS_API_KEY=your_key_here
3. Install dependencies: `pip install -r requirements.txt`
4. Run: `python airport_distance.py`

## Results
Example output if you put in latitude and longitude coordinates 
({"Lat": 37.20006544787742, "Lon": -112.98700801248012})
of Zion Canyon Visitor Center 
{'Airport Name': 'St George Regional', 'City': 'St. George', 'State': 'UT', 'Enplanements': 161201, 'Driving Distance (miles)': 47.038406071000004}