import mysql.connector

from db import get_connection
from validation import validate_customer, validate_customer_id


# READ: Get all customers
def get_all_customers():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "SELECT * FROM customers ORDER BY customer_id"
        )

        customers = cursor.fetchall()
        return customers

    except mysql.connector.Error as error:
        print(f"Database Error: {error}")
        return []

    finally:
        cursor.close()
        connection.close()


# CREATE: Add a new customer
def add_customer(customer_name, email, phone):
    customer_name, email, phone = validate_customer(
        customer_name,
        email,
        phone
    )

    connection = get_connection()
    cursor = connection.cursor()

    try:
        sql = """
        INSERT INTO customers
        (customer_name, email, phone)
        VALUES (%s, %s, %s)
        """

        values = (
            customer_name,
            email or None,
            phone or None
        )

        cursor.execute(sql, values)
        connection.commit()

        return cursor.lastrowid

    except mysql.connector.Error:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


# DELETE: Delete a customer
def delete_customer(customer_id):
    customer_id = validate_customer_id(customer_id)

    connection = get_connection()
    cursor = connection.cursor()

    try:
        sql = """
        DELETE FROM customers
        WHERE customer_id = %s
        """

        cursor.execute(sql, (customer_id,))

        if cursor.rowcount == 0:
            raise ValueError("Customer ID not found")

        connection.commit()
        return True

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()

def update_customer(customer_id, customer_name, email, phone):
    customer_id = validate_customer_id(customer_id)
    customer_name, email, phone = validate_customer(
        customer_name, email, phone
    )

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            UPDATE customers
            SET customer_name = %s,
                email = %s,
                phone = %s
            WHERE customer_id = %s
            """,
            (customer_name, email, phone, customer_id)
        )

        updated_rows = cursor.rowcount
        connection.commit()

        return updated_rows > 0

    except mysql.connector.Error:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()