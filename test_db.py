from database.db_connection import create_connection

conn = create_connection()
if conn:
    print("Connection Test Successful")
    conn.close()
