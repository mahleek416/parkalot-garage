from database.connection import get_connection
import mysql.connector
from models.vehicle import Vehicle


# ------------------------
# CREATE
# ------------------------
def create_vehicle(registration_number, vehicle_type, customer_id):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        query = """
            INSERT INTO Vehicle (registration_number, vehicle_type, customer_id)
            VALUES (%s, %s, %s)
        """
        values = (registration_number, vehicle_type, customer_id)

        cursor.execute(query, values)
        conn.commit()
        return cursor.lastrowid

    except mysql.connector.IntegrityError as e:
        conn.rollback()

        # 1062 = duplicate key (registration_number unique)
        if e.errno == 1062:
            print("❌ Registration number already exists.")
            return None

        # 1452 = foreign key fails (customer_id does not exist)
        if e.errno == 1452:
            print("❌ Customer ID does not exist (foreign key failed).")
            return None

        raise

    finally:
        cursor.close()
        conn.close()


# ------------------------
# READ ONE
# ------------------------
def get_vehicle_by_id(vehicle_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM Vehicle WHERE vehicle_id = %s", (vehicle_id,))
        row = cursor.fetchone()
        return Vehicle(**row) if row else None
    finally:
        cursor.close()
        conn.close()


# ------------------------
# READ ALL
# ------------------------
def get_all_vehicles():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM Vehicle ORDER BY vehicle_id DESC")
        rows = cursor.fetchall()
        return [Vehicle(**row) for row in rows]
    finally:
        cursor.close()
        conn.close()


# ------------------------
# UPDATE
# ------------------------
def update_vehicle(vehicle_id, registration_number=None, vehicle_type=None, customer_id=None):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        # fetch existing first
        cursor.execute("SELECT * FROM Vehicle WHERE vehicle_id = %s", (vehicle_id,))
        existing = cursor.fetchone()
        if not existing:
            print("❌ Vehicle not found.")
            return False

        new_reg = registration_number if registration_number is not None else existing["registration_number"]
        new_type = vehicle_type if vehicle_type is not None else existing["vehicle_type"]
        new_customer_id = customer_id if customer_id is not None else existing["customer_id"]

        query = """
            UPDATE Vehicle
            SET registration_number = %s, vehicle_type = %s, customer_id = %s
            WHERE vehicle_id = %s
        """
        values = (new_reg, new_type, new_customer_id, vehicle_id)

        cursor.execute(query, values)
        conn.commit()
        return True

    except mysql.connector.IntegrityError as e:
        conn.rollback()

        if e.errno == 1062:
            print("❌ Registration number already exists.")
            return False

        if e.errno == 1452:
            print("❌ Customer ID does not exist (foreign key failed).")
            return False

        raise

    finally:
        cursor.close()
        conn.close()


# ------------------------
# DELETE
# ------------------------
def delete_vehicle(vehicle_id):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("DELETE FROM Vehicle WHERE vehicle_id = %s", (vehicle_id,))
        conn.commit()

        if cursor.rowcount == 0:
            print("❌ Vehicle not found.")
            return False

        return True

    finally:
        cursor.close()
        conn.close()