from database.connection import get_connection
import mysql.connector
from models.garage import Garage


# ------------------------
# CREATE
# ------------------------
def create_garage(name, location, total_capacity):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        query = """
            INSERT INTO Garage (name, location, total_capacity)
            VALUES (%s, %s, %s)
        """
        values = (name, location, total_capacity)

        cursor.execute(query, values)
        conn.commit()
        return cursor.lastrowid

    except mysql.connector.IntegrityError as e:
        conn.rollback()

        # If you have UNIQUE constraints (e.g. unique name), handle nicely
        if e.errno == 1062:
            print("❌ Garage already exists (duplicate value).")
            return None

        raise

    finally:
        cursor.close()
        conn.close()


# ------------------------
# READ ONE
# ------------------------
def get_garage_by_id(garage_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM Garage WHERE garage_id = %s", (garage_id,))
        row = cursor.fetchone()
        return Garage(**row) if row else None
    finally:
        cursor.close()
        conn.close()


# ------------------------
# READ ALL
# ------------------------
def get_all_garages():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM Garage ORDER BY garage_id DESC")
        rows = cursor.fetchall()
        return [Garage(**row) for row in rows]
    finally:
        cursor.close()
        conn.close()


# ------------------------
# UPDATE
# ------------------------
def update_garage(garage_id, name=None, location=None, total_capacity=None):
    fields = []
    values = []

    if name is not None:
        fields.append("name = %s")
        values.append(name)

    if location is not None:
        fields.append("location = %s")
        values.append(location)

    if total_capacity is not None:
        fields.append("total_capacity = %s")
        values.append(total_capacity)

    if not fields:
        return False  # nothing to update

    conn = get_connection()
    cursor = conn.cursor()

    try:
        query = f"UPDATE Garage SET {', '.join(fields)} WHERE garage_id = %s"
        values.append(garage_id)

        cursor.execute(query, tuple(values))
        conn.commit()
        return cursor.rowcount > 0

    except mysql.connector.IntegrityError as e:
        conn.rollback()
        if e.errno == 1062:
            print("❌ Update failed (duplicate value).")
            return False
        raise

    finally:
        cursor.close()
        conn.close()


# ------------------------
# DELETE
# ------------------------
def delete_garage(garage_id):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("DELETE FROM Garage WHERE garage_id = %s", (garage_id,))
        conn.commit()
        return cursor.rowcount > 0
    finally:
        cursor.close()
        conn.close()