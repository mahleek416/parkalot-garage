from fastapi import APIRouter, HTTPException
from typing import List

from api.db_helpers import fetch_one, fetch_all, execute_write
from api.schemas import ReservationCreate, ReservationOut

router = APIRouter()


@router.get("/", response_model=List[ReservationOut])
def list_reservations():
    return fetch_all("SELECT * FROM Reservation ORDER BY reservation_id DESC")


@router.get("/{reservation_id}", response_model=ReservationOut)
def get_reservation(reservation_id: int):
    row = fetch_one(
        "SELECT * FROM Reservation WHERE reservation_id=%s",
        (reservation_id,),
    )
    if not row:
        raise HTTPException(status_code=404, detail="Reservation not found")
    return row


@router.post("/", response_model=dict)
def create_reservation(payload: ReservationCreate):
    # 1) time sanity check
    if payload.end_time <= payload.start_time:
        raise HTTPException(status_code=400, detail="end_time must be after start_time")

    # 2) check parking space exists + is available
    space = fetch_one(
        "SELECT space_id, status FROM ParkingSpace WHERE space_id=%s",
        (payload.parking_space_id,),
    )
    if not space:
        raise HTTPException(status_code=404, detail="Parking space not found")

    if str(space["status"]).lower() != "available":
        raise HTTPException(status_code=409, detail="Parking space is not available")

    # 3) insert reservation
    new_id = execute_write(
        """
        INSERT INTO Reservation
        (start_time, end_time, reservation_type, vehicle_id, parking_space_id, contract_id)
        VALUES (%s, %s, %s, %s, %s, %s)
        """,
        (
            payload.start_time,
            payload.end_time,
            payload.reservation_type,
            payload.vehicle_id,
            payload.parking_space_id,
            payload.contract_id,
        ),
    )

    # 4) mark space as occupied
    execute_write(
        "UPDATE ParkingSpace SET status=%s WHERE space_id=%s",
        ("occupied", payload.parking_space_id),
    )

    return {"reservation_id": new_id, "space_status": "occupied"}


@router.delete("/{reservation_id}", response_model=dict)
def delete_reservation(reservation_id: int):
    # 1) find reservation (so we know which space to free)
    row = fetch_one(
        "SELECT reservation_id, parking_space_id FROM Reservation WHERE reservation_id=%s",
        (reservation_id,),
    )
    if not row:
        raise HTTPException(status_code=404, detail="Reservation not found")

    space_id = row["parking_space_id"]

    # 2) delete reservation
    execute_write("DELETE FROM Reservation WHERE reservation_id=%s", (reservation_id,))

    # 3) mark space as available again
    execute_write(
        "UPDATE ParkingSpace SET status=%s WHERE space_id=%s",
        ("available", space_id),
    )

    return {"deleted": True, "space_status": "available"}