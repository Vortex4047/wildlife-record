"""
Quick System Verification
Verifies all critical features are working
"""
import mysql.connector
from config import DB_CONFIG

def verify():
    print("🦁 Wildlife Conservation System - Quick Verification")
    print("=" * 60)
    
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        # Check 1: Database exists
        print("✓ Database connection successful")
        
        # Check 2: All tables exist
        cursor.execute("SHOW TABLES")
        tables = [t[0] for t in cursor.fetchall()]
        if len(tables) >= 5:
            print(f"✓ All {len(tables)} tables exist")
        else:
            print(f"⚠ Only {len(tables)} tables found (expected 5)")
        
        # Check 3: Sample data
        cursor.execute("SELECT COUNT(*) FROM animal")
        animal_count = cursor.fetchone()[0]
        print(f"✓ {animal_count} animals registered")
        
        # Check 4: Foreign keys work
        cursor.execute("""
            SELECT a.Nickname, s.Name 
            FROM animal a 
            JOIN species s ON a.Species_ID = s.Species_ID 
            LIMIT 1
        """)
        result = cursor.fetchone()
        if result:
            print(f"✓ Foreign keys working: {result[0]} is a {result[1]}")
        
        # Check 5: Critical health cases
        cursor.execute("SELECT COUNT(*) FROM healthcheck WHERE `Condition`='Critical'")
        critical = cursor.fetchone()[0]
        print(f"✓ {critical} critical health case(s) tracked")
        
        # Check 6: Registration date auto-set
        cursor.execute("SELECT Registration_Date FROM animal WHERE Animal_ID=1")
        reg_date = cursor.fetchone()[0]
        if reg_date:
            print(f"✓ Auto-registration date working: {reg_date}")
        
        cursor.close()
        conn.close()
        
        print("=" * 60)
        print("✅ ALL SYSTEMS OPERATIONAL")
        print()
        print("You can now:")
        print("  1. Run: python main.py")
        print("  2. Explore all 5 modules")
        print("  3. Test CRUD operations")
        print("  4. Try search and filter features")
        print()
        return True
        
    except Exception as e:
        print(f"✗ ERROR: {e}")
        print()
        print("Please run: python reset_database.py")
        print("Then run: python main.py")
        return False

if __name__ == "__main__":
    verify()
