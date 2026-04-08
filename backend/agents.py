import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from database import get_db

class DataAgent:
    def __init__(self):
        self.db = get_db()
    
    def fetch_traffic(self):
        return pd.DataFrame(list(self.db.traffic_data.find({}, {"_id": 0})))
        
    def fetch_buses(self):
        return pd.DataFrame(list(self.db.bus_data.find({}, {"_id": 0})))
        
    def fetch_weather(self):
        return pd.DataFrame(list(self.db.weather_data.find({}, {"_id": 0})))
        
    def fetch_parking(self):
        return pd.DataFrame(list(self.db.parking_data.find({}, {"_id": 0})))

class ProcessingAgent:
    def clean_data(self, df):
        if df.empty:
            return df
        # Basic cleaning: handle missing values
        return df.ffill().bfill()

class PredictionAgent:
    def predict_congestion(self, traffic_df, weather_df):
        if traffic_df.empty or weather_df.empty:
            return []
        
        # Merge traffic and weather to find impact
        merged = pd.merge(traffic_df, weather_df, on="area", how="left")
        
        # Simple rule-based prediction for mock purposes
        # Instead of real ML which needs historical data, we build a synthetic model logic
        predictions = []
        for _, row in merged.iterrows():
            base_congestion = row['congestion_level']
            predicted = base_congestion
            impact = "Low"
            
            if row['condition'] in ['Rain', 'Heavy Rain']:
                predicted = min(100, base_congestion * 1.3)
                impact = "High"
            elif row['condition'] == 'Clear':
                predicted = max(0, base_congestion * 0.8)
            
            predictions.append({
                "area": row['area'],
                "current_congestion": base_congestion,
                "predicted_congestion": round(predicted, 2),
                "weather_condition": row['condition'],
                "weather_impact": impact
            })
        return predictions

class RouteAgent:
    def suggest_route(self, s_area, d_area, traffic_df):
        if traffic_df.empty:
            return None
        s_data = traffic_df[traffic_df['area'] == s_area]
        d_data = traffic_df[traffic_df['area'] == d_area]
        
        if s_data.empty or d_data.empty:
            return {"error": "Area not found"}
        
        status = "Direct Route Recommended."
        if s_data['congestion_level'].values[0] > 70 or d_data['congestion_level'].values[0] > 70:
            status = "High Congestion Detected. Recommend Alternative Route (via less traffic nodes)."
            
        return {
            "source": s_area,
            "destination": d_area,
            "status": status,
            "source_congestion": int(s_data['congestion_level'].values[0]),
            "dest_congestion": int(d_data['congestion_level'].values[0])
        }

class ParkingAgent:
    def get_availability(self, area, parking_df):
        if parking_df.empty:
            return None
        area_parking = parking_df[parking_df['area'] == area]
        if area_parking.empty:
            return {"error": "No parking data for this area"}
            
        return area_parking.to_dict(orient="records")[0]

class DecisionAgent:
    def __init__(self):
        self.data_agent = DataAgent()
        self.proc_agent = ProcessingAgent()
        self.pred_agent = PredictionAgent()
        self.route_agent = RouteAgent()
        self.parking_agent = ParkingAgent()
        
    def generate_dashboard_insights(self):
        traffic = self.proc_agent.clean_data(self.data_agent.fetch_traffic())
        weather = self.proc_agent.clean_data(self.data_agent.fetch_weather())
        parking = self.proc_agent.clean_data(self.data_agent.fetch_parking())
        buses = self.proc_agent.clean_data(self.data_agent.fetch_buses())
        
        predictions = self.pred_agent.predict_congestion(traffic, weather)
        
        # Handle timestamp json serialization for preview
        if 'timestamp' in traffic.columns:
            traffic['timestamp'] = traffic['timestamp'].astype(str)
            
        return {
            "traffic_overview": traffic.to_dict(orient="records") if not traffic.empty else [],
            "weather_impact": predictions,
            "parking_summary": parking.to_dict(orient="records") if not parking.empty else [],
            "bus_routes": buses.to_dict(orient="records") if not buses.empty else []
        }
        
    def get_recommendations_for_user(self, source, destination):
        traffic = self.proc_agent.clean_data(self.data_agent.fetch_traffic())
        parking = self.proc_agent.clean_data(self.data_agent.fetch_parking())
        buses = self.proc_agent.clean_data(self.data_agent.fetch_buses())
        
        route_info = self.route_agent.suggest_route(source, destination, traffic)
        parking_info = self.parking_agent.get_availability(destination, parking)
        
        buses_in_source = buses[buses['current_location'] == source]
        
        return {
            "route_analysis": route_info,
            "parking_at_destination": parking_info,
            "recommended_buses_from_source": buses_in_source.to_dict(orient="records") if not buses_in_source.empty else []
        }
