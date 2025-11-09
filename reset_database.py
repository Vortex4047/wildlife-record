"""
Reset Database - Drops and recreates the wildlife_conservation database
"""
import mysql.connector
from mysql.connector import Error

print("=" * 70)
print("DATABASE RESET TOOL")
print("=" * 70)
print()

try:
    # Connect to MySQL
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='tiger'
    )
    cursor = conn.cursor()
    
    print("✓ Connected to MySQL server")
    print()
    
    # Drop database if exists
    print("Dropping 'wildlife_conservation' database if it exists...")
    cursor.execute("DROP DATABASE IF EXISTS wildlife_conservation")
    print("✓ Database dropped (if it existed)")
    print()
    
    print("Database has been reset!")
    print("Now run: python main.py")
    print()
    print("The application will automatically:")
    print("  1. Create the database")
    print("  2. Create all tables")
    print("  3. Insert sample data")
    
    cursor.close()
    conn.close()
    
except Error as e:
    print(f"✗ ERROR: {e}")
    print()
    print("Make sure MySQL is running and password is correct in config.py")

print()
print("=" * 70)
