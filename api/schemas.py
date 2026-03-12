from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# -------- GARAGE --------
class GarageOut(BaseModel):
    garage_id: int
    name: str
    location: str
    capacity: int  # ✅ matches what your API/DB returns

# -------- VEHICLE --------
class VehicleCreate(BaseModel):
    plate_number: str
    vehicle_type: str
    customer_id: int

class VehicleOut(BaseModel):
    vehicle_id: int
    plate_number: str
    vehicle_type: str
    customer_id: int

# -------- SPACE --------
class SpaceOut(BaseModel):
    space_id: int
    level: int
    space_number: str
    status: str
    garage_id: int

# -------- RESERVATION --------
class ReservationCreate(BaseModel):
    start_time: datetime
    end_time: datetime
    reservation_type: str
    vehicle_id: int
    parking_space_id: int
    contract_id: Optional[int] = None

class ReservationOut(BaseModel):
    reservation_id: int
    start_time: datetime
    end_time: datetime
    reservation_type: str
    vehicle_id: int
    parking_space_id: int
    contract_id: Optional[int] = None