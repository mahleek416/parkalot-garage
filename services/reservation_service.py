from database.connection import get_connection
from models.reservation import Reservation
from services.parking_space_service import update_space_status


# ------------------------
# CREATE RESERVATION
# ------------------------
def create_reservation(
    start_time,
    end_time,
    reservation_type,
    vehicle_id,
    parking_space_id,
    contract_id=None
):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        # 1️⃣ Check space availability
        cursor.execute(
            "SELECT status FROM ParkingSpace WHERE space_id = %s",
            (parking_space_id,)
        )
        space = cursor.fetchone()

        if not space:
            print("❌ Parking space not found.")
            return None

        if space["status"] == "occupied":
            print("❌ Space already occupied.")
            return None

        # 2️⃣ Insert reservation
        query = """
            INSERT INTO Reservation
            (start_time, end_time, reservation_type,
             vehicle_id, parking_space_id, contract_id)
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        cursor.execute(query, (
            start_time,
            end_time,
            reservation_type,
            vehicle_id,
            parking_space_id,
            contract_id
        ))

        conn.commit()
        reservation_id = cursor.lastrowid

        # 3️⃣ Mark space as occupied
        update_space_status(parking_space_id, "occupied")

        return reservation_id

    finally:
        cursor.close()
        conn.close()


# ------------------------
# READ ONE
# ------------------------
def get_reservation_by_id(reservation_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT * FROM Reservation WHERE reservation_id = %s",
            (reservation_id,)
        )
        row = cursor.fetchone()
        return Reservation(**row) if row else None
    finally:
        cursor.close()
        conn.close()


# ------------------------
# DELETE
# ------------------------
def delete_reservation(reservation_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        # Get space first
        cursor.execute(
            "SELECT parking_space_id FROM Reservation WHERE reservation_id = %s",
            (reservation_id,)
        )
        row = cursor.fetchone()

        if not row:
            return False

        space_id = row["parking_space_id"]

        # Delete reservation
        cursor.execute(
            "DELETE FROM Reservation WHERE reservation_id = %s",
            (reservation_id,)
        )
        conn.commit()

        # Free the space
        update_space_status(space_id, "available")

        return True

    finally:
        cursor.close()
        conn.close()