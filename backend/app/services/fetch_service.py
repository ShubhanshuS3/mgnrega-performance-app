import requests
from app.core.database import SessionLocal
from app.models.district_model import DistrictPerformance
from datetime import datetime

# Example Open API endpoint — replace with actual MGNREGA API link from data.gov.in
API_URL = "https://api.data.gov.in/resource/mgnrega-sample-endpoint?format=json"

def fetch_and_store_district_data(district_name: str):
    db = SessionLocal()
    try:
        # Fetch data from the open API
        response = requests.get(API_URL)
        data = response.json()

        # Sample data extraction (you'll customize this based on actual API format)
        total_persondays = 10000  # replace with real data
        households_worked = 1500
        expenditure = 230000.5

        record = DistrictPerformance(
            district_name=district_name,
            month=datetime.now().strftime("%B-%Y"),
            total_persondays=total_persondays,
            households_worked=households_worked,
            expenditure=expenditure,
            last_updated=datetime.now()
        )

        db.add(record)
        db.commit()
        return {"message": f"Data for {district_name} saved successfully!"}

    except Exception as e:
        return {"error": str(e)}
    finally:
        db.close()
