from database.connection import get_connection
from models.parking_space import ParkingSpace


# ------------------------
# CREATE
# ------------------------
def create_space(garage_id, level, space_number):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        query = """
            INSERT INTO ParkingSpace
            (level, space_number, status, garage_id)
            VALUES (%s, %s, %s, %s)
        """

        cursor.execute(query, (level, space_number, "available", garage_id))
        conn.commit()
        return cursor.lastrowid
    finally:
        cursor.close()
        conn.close()


# ------------------------
# READ ONE
# ------------------------
def get_space_by_id(space_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT * FROM ParkingSpace WHERE space_id = %s",
            (space_id,)
        )
        row = cursor.fetchone()
        return ParkingSpace(**row) if row else None
    finally:
        cursor.close()
        conn.close()


# ------------------------
# READ ALL
# ------------------------
def get_all_spaces():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM ParkingSpace")
        rows = cursor.fetchall()
        return [ParkingSpace(**row) for row in rows]
    finally:
        cursor.close()
        conn.close()


# ------------------------
# UPDATE STATUS
# ------------------------
def update_space_status(space_id, new_status):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "UPDATE ParkingSpace SET status = %s WHERE space_id = %s",
            (new_status, space_id)
        )
        conn.commit()
        return cursor.rowcount > 0
    finally:
        cursor.close()
        conn.close()


# ------------------------
# DELETE
# ------------------------
def delete_space(space_id):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "DELETE FROM ParkingSpace WHERE space_id = %s",
            (space_id,)
        )
        conn.commit()
        return cursor.rowcount > 0
    finally:
        cursor.close()
        conn.close()