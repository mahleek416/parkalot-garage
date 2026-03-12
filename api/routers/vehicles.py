from fastapi import APIRouter
from api.db_helpers import fetch_all, execute_write
from api.schemas import VehicleCreate, VehicleOut
from typing import List, Optional

router = APIRouter()

@router.get("/", response_model=List[VehicleOut])
def list_vehicles(customer_id: Optional[int] = None):
    if customer_id:
        return fetch_all("SELECT * FROM Vehicle WHERE customer_id=%s ORDER BY vehicle_id DESC", (customer_id,))
    return fetch_all("SELECT * FROM Vehicle ORDER BY vehicle_id DESC")

@router.post("/", response_model=dict)
def create_vehicle(payload: VehicleCreate):
    new_id = execute_write(
        """
        INSERT INTO Vehicle (plate_number, vehicle_type, customer_id)
        VALUES (%s, %s, %s)
        """,
        (payload.plate_number, payload.vehicle_type, payload.customer_id)
    )
    return {"vehicle_id": new_id}