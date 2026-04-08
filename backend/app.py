from fastapi import FastAPI
from agents import DecisionAgent

app = FastAPI(title="Smart City Analytics API")
decision_agent = DecisionAgent()

@app.get("/")
def read_root():
    return {"message": "Welcome to Smart City API"}

@app.get("/api/dashboard")
def get_dashboard():
    return decision_agent.generate_dashboard_insights()

@app.get("/api/recommend/{source}/{destination}")
def get_recommend(source: str, destination: str):
    return decision_agent.get_recommendations_for_user(source, destination)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
