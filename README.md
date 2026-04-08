# Autonomous Multi-Agent Smart Traffic & Parking Analytics System

A simple web application leveraging a multi-agent architectural pattern to collect, analyze, and present smart city data. The system utilizes real-time structured datasets representing Traffic, Bus locations, Weather conditions, and Parking availability in a modern dashboard interface built specifically for a beginner-friendly context.

## 🚀 Technologies Used
- **Backend Framework**: Python FastAPI
- **Frontend Dashboard**: Streamlit
- **Database**: MongoDB (via `pymongo`)
- **Data Engineering**: Pandas, NumPy
- **Visualizations**: Matplotlib
- **Agents Structure**: Mocked architecture utilizing Decision Agent, Prediction Agent, Route Agent, Data Agent, and Parking Agent paradigms.

## 📂 Project Structure
```text
c:/Chatgpt/smart-city-app/
├── backend/
│   ├── app.py           # FastAPI service handling the API endpoints
│   ├── agents.py        # Logic defining multiple AI Agents 
│   └── database.py      # MongoDB connections
├── frontend/
│   └── app.py           # Streamlit UI dashboard
├── scripts/
│   └── load_data.py     # Script to generate synthetic data and insert to MongoDB
├── datasets/
│   └── bmtc.csv         # BMTC bus data 
├── requirements.txt     # Dependency list
└── README.md            # Guidelines to execute
```

## ⚙️ Setup Instructions

### 1. Requirements Checklist
- Python 3.9+
- MongoDB Compass installed and running locally on standard port `27017`.

### 2. Install Packages
Open your terminal and install the required dependencies:
```bash
pip install -r requirements.txt
```

### 3. Load Synthetic Datasets into MongoDB
We dynamically load the data from `datasets/bmtc.csv` and generate comprehensive traffic, weather, and parking telemetry systems automatically based on the areas present in the dataset.
```bash
python scripts/load_data.py
```
*(Ensure MongoDB is running before executing this script.)*

### 4. Running the Application Stack

You will need two terminal sessions running concurrently.

**Terminal 1: Start the Backend (FastAPI)**
```bash
cd backend
python app.py
```
The FastAPI instance will be available at [http://localhost:8000](http://localhost:8000)

**Terminal 2: Start the Frontend (Streamlit)**
```bash
cd frontend
streamlit run app.py
```
The application will launch your default web browser accessing the interactive dashboard. You can also view it at [http://localhost:8501](http://localhost:8501)
