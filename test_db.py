
from database import test_database_connection

if __name__ == "__main__":
    try:
        rows = test_database_connection()
        print("Supabase connection successful!")
        print("Query result:", rows)
    except Exception as exc:
        print("Database connection failed.")
        print(type(exc).__name__, str(exc))