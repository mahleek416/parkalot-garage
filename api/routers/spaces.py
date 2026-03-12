from fastapi import APIRouter
from api.db_helpers import fetch_all
from api.schemas import SpaceOut
from typing import List
from datetime import datetime

router = APIRouter()

@router.get("/", response_model=List[SpaceOut])
def list_spaces(garage_id: int):
    return fetch_all(
        "SELECT * FROM ParkingSpace WHERE garage_id=%s ORDER BY space_id DESC",
        (garage_id,)
    )

@router.get("/available", response_model=List[SpaceOut])
def available_spaces(garage_id: int, start: datetime, end: datetime):
    # A space is available if:
    # - status = 'available'
    # - and there is NO reservation overlapping the requested time window
    return fetch_all(
        """
        SELECT ps.*
        FROM ParkingSpace ps
        WHERE ps.garage_id = %s
          AND ps.status = 'available'
          AND NOT EXISTS (
              SELECT 1
              FROM Reservation r
              WHERE r.parking_space_id = ps.space_id
                AND r.start_time < %s
                AND r.end_time > %s
          )
        ORDER BY ps.level, ps.space_number
        """,
        (garage_id, end, start)
    )