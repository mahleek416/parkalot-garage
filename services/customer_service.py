from database.connection import get_connection
import mysql.connector
from models.customer import Customer


# ------------------------
# CREATE
# ------------------------
def create_customer(first_name, last_name, email, phone, customer_type):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        query = """
            INSERT INTO Customer
            (first_name, last_name, email, phone, customer_type, account_status)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        values = (first_name, last_name, email, phone, customer_type, "active")

        cursor.execute(query, values)
        conn.commit()

        return cursor.lastrowid

    except mysql.connector.IntegrityError as e:
        conn.rollback()

        # Duplicate email
        if e.errno == 1062:
            print("❌ Email already exists.")
            return None

        raise

    finally:
        cursor.close()
        conn.close()


# ------------------------
# READ ONE
# ------------------------
def get_customer_by_id(customer_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM Customer WHERE customer_id = %s", (customer_id,))
        row = cursor.fetchone()
        return Customer(**row) if row else None
    finally:
        cursor.close()
        conn.close()


# ------------------------
# READ ALL
# ------------------------
def get_all_customers():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM Customer ORDER BY customer_id DESC")
        rows = cursor.fetchall()
        return [Customer(**row) for row in rows]
    finally:
        cursor.close()
        conn.close()


# ------------------------
# UPDATE
# ------------------------
def update_customer(customer_id, first_name=None, last_name=None, email=None, phone=None, customer_type=None, account_status=None):
    """
    Updates ONLY fields provided (non-None).
    Returns True if updated, False if nothing updated / customer not found.
    """
    fields = []
    values = []

    if first_name is not None:
        fields.append("first_name = %s")
        values.append(first_name)

    if last_name is not None:
        fields.append("last_name = %s")
        values.append(last_name)

    if email is not None:
        fields.append("email = %s")
        values.append(email)

    if phone is not None:
        fields.append("phone = %s")
        values.append(phone)

    if customer_type is not None:
        fields.append("customer_type = %s")
        values.append(customer_type)

    if account_status is not None:
        fields.append("account_status = %s")
        values.append(account_status)

    # Nothing to update
    if not fields:
        return False

    conn = get_connection()
    cursor = conn.cursor()

    try:
        query = f"UPDATE Customer SET {', '.join(fields)} WHERE customer_id = %s"
        values.append(customer_id)

        cursor.execute(query, tuple(values))
        conn.commit()

        return cursor.rowcount > 0

    except mysql.connector.IntegrityError as e:
        conn.rollback()

        # Duplicate email attempt
        if e.errno == 1062:
            print("❌ Cannot update: email already exists.")
            return False

        raise

    finally:
        cursor.close()
        conn.close()


# ------------------------
# DELETE
# ------------------------
def delete_customer(customer_id):
    """
    Deletes a customer by ID.
    Returns True if deleted, False if customer not found.
    """
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("DELETE FROM Customer WHERE customer_id = %s", (customer_id,))
        conn.commit()
        return cursor.rowcount > 0
    finally:
        cursor.close()
        conn.close()