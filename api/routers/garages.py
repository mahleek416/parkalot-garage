from fastapi import APIRouter
from typing import List
from api.db_helpers import fetch_all
from api.schemas import GarageOut

router = APIRouter()

@router.get("/", response_model=List[GarageOut])
def list_garages():
    return fetch_all("SELECT garage_id, name, location, total_capacity AS capacity FROM Garage ORDER BY garage_id DESC")