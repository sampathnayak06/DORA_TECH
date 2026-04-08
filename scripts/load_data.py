import pymongo
import random
import pandas as pd
import os
from datetime import datetime

def load_data():
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    db = client["smart_city"]
    
    # Clean old data
    db.traffic_data.drop()
    db.bus_data.drop()
    db.weather_data.drop()
    db.parking_data.drop()

    # Load BMTC info
    csv_path = os.path.join(os.path.dirname(__file__), '..', 'datasets', 'bmtc.csv')
    try:
         df = pd.read_csv(csv_path)
         bmtc_records = df.to_dict(orient="records")
    except Exception as e:
         bmtc_records = []
         print("Warning: bmtc.csv not found or cannot be read.", e)

    areas = set()
    buses = []
    
    for record in bmtc_records:
        source = record.get("source")
        dest = record.get("destination")
        bus_no = record.get("bus_no")
        via = record.get("via")
        
        if source: areas.add(source)
        if dest: areas.add(dest)
        if via: areas.add(via)
            
        buses.append({
            "route_id": str(bus_no),
            "current_location": source,
            "destination": dest,
            "via": via,
            "estimated_arrival_mins": random.randint(2, 45),
            "occupancy_level": random.choice(["Low", "Medium", "High"])
        })
    
    if not areas:
        areas = ["Koramangala", "Indiranagar", "Whitefield", "Marathahalli", "Madiwala", "HSR Layout", "Electronic City", "MG Road"]
    else:
        areas = list(areas)

    # Insert Buses
    if buses:
        db.bus_data.insert_many(buses)

    # Generate Traffic Data
    traffic = []
    for area in areas:
        traffic.append({
            "area": area,
            "congestion_level": random.randint(10, 100), # 10 to 100%
            "average_speed_kmh": random.randint(5, 60),
            "timestamp": datetime.now()
        })
    db.traffic_data.insert_many(traffic)

    # Generate Weather Data
    weathers = []
    conditions = ["Clear", "Rain", "Cloudy", "Heavy Rain"]
    for area in areas:
        weathers.append({
            "area": area,
            "condition": random.choice(conditions),
            "temperature_c": random.randint(20, 35),
            "precipitation_mm": random.randint(0, 50) if random.choice([True, False]) else 0
        })
    db.weather_data.insert_many(weathers)

    # Generate Parking Data
    parking = []
    for area in areas:
        total = random.randint(20, 200)
        available = random.randint(0, total)
        parking.append({
            "area": area,
            "total_slots": total,
            "available_slots": available,
            "price_per_hour": random.choice([20, 30, 40, 50, 60, 100])
        })
    db.parking_data.insert_many(parking)

    print("Data successfully loaded into MongoDB compass database 'smart_city'!")

if __name__ == "__main__":
    load_data()
