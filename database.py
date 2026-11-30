

import sqlite3
import os


# 1. Connect to the database
def create_connection():
    database_path = os.getenv("DATABASE_PATH", "udhaar.db")

    # Create the parent folder if it doesn't exist
    database_folder = os.path.dirname(database_path)
    if database_folder:
        os.makedirs(database_folder, exist_ok=True)

    connection = sqlite3.connect(database_path)
    return connection



# 2. Create transactions table
def create_table():
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT NOT NULL,
            amount REAL NOT NULL,
            transaction_type TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


# 3. Save a transaction
def save_transaction(customer_name, amount, transaction_type):

    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO transactions
        (customer_name, amount, transaction_type)
        VALUES (?, ?, ?)
        """,
        (customer_name, amount, transaction_type)
    )

    connection.commit()
    connection.close()


# 4. Calculate total outstanding balance
def get_total_outstanding():

    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            COALESCE(
                SUM(
                    CASE
                        WHEN transaction_type = 'credit' THEN amount
                        WHEN transaction_type = 'repayment' THEN -amount
                        ELSE 0
                    END
                ),
                0
            )
        FROM transactions
    """)

    result = cursor.fetchone()[0]

    connection.close()

    return result


# 5. Show all saved transactions
def show_all_transactions():

    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, customer_name, amount, transaction_type, created_at
        FROM transactions
        ORDER BY id
    """)

    records = cursor.fetchall()

    connection.close()

    if not records:
        print("No transactions found.")
    else:
        for record in records:
            print(record)


# 6. Calculate today's new udhaar
def get_today_credit():

    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COALESCE(SUM(amount), 0)
        FROM transactions
        WHERE transaction_type = 'credit'
        AND date(created_at, 'localtime') = date('now', 'localtime')
    """)

    result = cursor.fetchone()[0]

    connection.close()

    return result


# 7. Calculate today's repayments
def get_today_repayments():
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COALESCE(SUM(amount), 0)
        FROM transactions
        WHERE transaction_type = 'repayment'
        AND date(created_at, 'localtime') = date('now', 'localtime')
    """)

    result = cursor.fetchone()[0]
    connection.close()

    return result


# 8. Get outstanding balance for one customer
def get_customer_outstanding(customer_name):
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COALESCE(
            SUM(
                CASE
                    WHEN transaction_type = 'credit' THEN amount
                    WHEN transaction_type = 'repayment' THEN -amount
                    ELSE 0
                END
            ),
            0
        )
        FROM transactions
        WHERE LOWER(TRIM(customer_name)) = LOWER(TRIM(?))
    """, (customer_name,))

    result = cursor.fetchone()[0]
    connection.close()

    return result


# 9. Get customer-wise ledger
def get_customer_ledger():
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            customer_name,
            SUM(
                CASE
                    WHEN transaction_type = 'credit' THEN amount
                    ELSE 0
                END
            ) AS total_udhaar,
            SUM(
                CASE
                    WHEN transaction_type = 'repayment' THEN amount
                    ELSE 0
                END
            ) AS total_repaid
        FROM transactions
        GROUP BY LOWER(TRIM(customer_name))
        ORDER BY customer_name
    """)

    records = cursor.fetchall()
    connection.close()

    return records


# 10. Get transaction history for one customer
def get_customer_history(customer_name):
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            transaction_type,
            amount,
            created_at
        FROM transactions
        WHERE LOWER(TRIM(customer_name)) = LOWER(TRIM(?))
        ORDER BY created_at DESC, id DESC
    """, (customer_name,))

    records = cursor.fetchall()
    connection.close()

    return records


# 11. Get list of all customers
def get_all_customers():
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT DISTINCT customer_name
        FROM transactions
        ORDER BY customer_name
    """)

    records = cursor.fetchall()
    connection.close()

    return [record[0] for record in records]


# 12. Get customer account summary
def get_customer_summary(customer_name):
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            COALESCE(SUM(
                CASE
                    WHEN transaction_type = 'credit' THEN amount
                    ELSE 0
                END
            ), 0) AS total_udhaar,

            COALESCE(SUM(
                CASE
                    WHEN transaction_type = 'repayment' THEN amount
                    ELSE 0
                END
            ), 0) AS total_repaid

        FROM transactions
        WHERE LOWER(TRIM(customer_name)) = LOWER(TRIM(?))
    """, (customer_name,))

    result = cursor.fetchone()
    connection.close()

    total_udhaar = result[0]
    total_repaid = result[1]
    balance = total_udhaar - total_repaid

    return total_udhaar, total_repaid, balance
