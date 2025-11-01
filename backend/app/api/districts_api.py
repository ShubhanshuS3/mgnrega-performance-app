from fastapi import APIRouter, HTTPException

router = APIRouter()

# Mock data for now (you can connect it to DB later)
district_data = [
    {"district": "Lucknow", "employment_days": 12500, "budget_utilized": 72.5},
    {"district": "Kanpur", "employment_days": 9400, "budget_utilized": 65.1},
    {"district": "Varanasi", "employment_days": 15000, "budget_utilized": 78.2},
]

# GET all districts
@router.get("/districts")
def get_districts():
    return district_data

# GET a specific district by name
@router.get("/district/{district_name}")
def get_district(district_name: str):
    for d in district_data:
        if d["district"].lower() == district_name.lower():
            return d
    raise HTTPException(status_code=404, detail="District not found")
