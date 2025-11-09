"""
Database Connection Diagnostic Tool
Run this to identify the exact connection issue
"""
import mysql.connector
from mysql.connector import Error

print("=" * 70)
print("DATABASE CONNECTION DIAGNOSTIC TOOL")
print("=" * 70)
print()

# Test 1: Check if mysql.connector is installed
print("✓ Test 1: Checking mysql-connector-python installation...")
try:
    import mysql.connector
    print("  ✓ mysql-connector-python is installed")
    print(f"  Version: {mysql.connector.__version__}")
except ImportError:
    print("  ✗ ERROR: mysql-connector-python is NOT installed")
    print("  Solution: Run 'pip install mysql-connector-python'")
    exit(1)

print()

# Test 2: Try to connect to MySQL server (without database)
print("✓ Test 2: Checking MySQL server connection...")
try:
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='tiger'
    )
    print("  ✓ Successfully connected to MySQL server!")
    print(f"  MySQL Version: {conn.get_server_info()}")
    conn.close()
except Error as e:
    print(f"  ✗ ERROR: Cannot connect to MySQL server")
    print(f"  Error Code: {e.errno}")
    print(f"  Error Message: {e.msg}")
    print()
    print("  POSSIBLE SOLUTIONS:")
    
    if e.errno == 2003:
        print("  1. MySQL server is not running")
        print("     - Windows: Check Services (services.msc) for MySQL")
        print("     - Mac: System Preferences → MySQL → Start")
        print("     - Linux: sudo systemctl start mysql")
    elif e.errno == 1045:
        print("  1. Incorrect password")
        print("     - Check your MySQL root password")
        print("     - Update password in config.py")
    elif e.errno == 1130:
        print("  1. Host 'localhost' is not allowed to connect")
        print("     - Check MySQL user permissions")
    else:
        print(f"  1. Unknown error (code {e.errno})")
        print("  2. Check MySQL installation")
    
    exit(1)

print()

# Test 3: Check if database exists
print("✓ Test 3: Checking if 'wildlife_conservation' database exists...")
try:
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='tiger'
    )
    cursor = conn.cursor()
    cursor.execute("SHOW DATABASES LIKE 'wildlife_conservation'")
    result = cursor.fetchone()
    
    if result:
        print("  ✓ Database 'wildlife_conservation' exists")
    else:
        print("  ⚠ Database 'wildlife_conservation' does NOT exist")
        print("  → This is OK! The application will create it automatically")
    
    cursor.close()
    conn.close()
except Error as e:
    print(f"  ✗ ERROR: {e}")

print()

# Test 4: Try full connection with database
print("✓ Test 4: Testing full connection (with database)...")
try:
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='tiger',
        database='wildlife_conservation'
    )
    print("  ✓ Successfully connected to wildlife_conservation database!")
    conn.close()
except Error as e:
    if e.errno == 1049:
        print("  ⚠ Database doesn't exist yet")
        print("  → This is OK! The application will create it on first run")
    else:
        print(f"  ✗ ERROR: {e}")

print()

# Test 5: Check user permissions
print("✓ Test 5: Checking user permissions...")
try:
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='tiger'
    )
    cursor = conn.cursor()
    cursor.execute("SHOW GRANTS FOR CURRENT_USER()")
    grants = cursor.fetchall()
    
    has_create_db = False
    for grant in grants:
        grant_str = str(grant[0])
        if 'ALL PRIVILEGES' in grant_str or 'CREATE' in grant_str:
            has_create_db = True
            break
    
    if has_create_db:
        print("  ✓ User has sufficient permissions")
    else:
        print("  ⚠ User may not have CREATE DATABASE permission")
        print("  Solution: Grant permissions with:")
        print("    GRANT ALL PRIVILEGES ON *.* TO 'root'@'localhost';")
    
    cursor.close()
    conn.close()
except Error as e:
    print(f"  ⚠ Could not check permissions: {e}")

print()
print("=" * 70)
print("DIAGNOSTIC COMPLETE")
print("=" * 70)
print()

# Final recommendation
print("RECOMMENDATIONS:")
print()

try:
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='tiger'
    )
    print("✓ Your MySQL connection is working!")
    print("✓ You can now run: python main.py")
    print()
    print("The application will automatically:")
    print("  1. Create the 'wildlife_conservation' database")
    print("  2. Create all tables")
    print("  3. Insert sample data")
    conn.close()
except Error as e:
    print("✗ MySQL connection is NOT working")
    print()
    print("STEPS TO FIX:")
    print("1. Make sure MySQL server is running")
    print("2. Verify your password is correct")
    print("3. Update config.py if needed")
    print()
    print(f"Current config.py settings:")
    print(f"  host: localhost")
    print(f"  user: root")
    print(f"  password: tiger")

print()
print("=" * 70)
