from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Enable CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "MGNREGA Performance API is running successfully!"}


# ✅ Endpoint to get all districts' data
@app.get("/districts")
def get_all_districts():
    data = [
        {"district": "Lucknow", "employment_days": 120, "budget_utilized": 85},
        {"district": "Kanpur", "employment_days": 98, "budget_utilized": 72},
        {"district": "Varanasi", "employment_days": 110, "budget_utilized": 79},
        {"district": "Prayagraj", "employment_days": 130, "budget_utilized": 91},
        {"district": "Gorakhpur", "employment_days": 95, "budget_utilized": 70},
    ]
    return data


# ✅ Endpoint to get data for one specific district
@app.get("/district/{district_name}")
def get_district_data(district_name: str):
    sample_data = {
        "Lucknow": {"district": "Lucknow", "employment_days": 120, "budget_utilized": 85},
        "Kanpur": {"district": "Kanpur", "employment_days": 98, "budget_utilized": 72},
        "Varanasi": {"district": "Varanasi", "employment_days": 110, "budget_utilized": 79},
        "Prayagraj": {"district": "Prayagraj", "employment_days": 130, "budget_utilized": 91},
        "Gorakhpur": {"district": "Gorakhpur", "employment_days": 95, "budget_utilized": 70},
    }

    if district_name in sample_data:
        return sample_data[district_name]
    else:
        return {"error": f"No data found for {district_name}"}
