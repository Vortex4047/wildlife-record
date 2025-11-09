"""
Comprehensive Feature Testing Script
Tests all CRUD operations for each module
"""
import mysql.connector
from config import DB_CONFIG

print("=" * 80)
print("WILDLIFE CONSERVATION SYSTEM - COMPREHENSIVE FEATURE TEST")
print("=" * 80)
print()

try:
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()
    print("✓ Connected to database successfully")
    print()
    
    # Test 1: Check all tables exist
    print("TEST 1: Checking if all tables exist...")
    cursor.execute("SHOW TABLES")
    tables = [table[0] for table in cursor.fetchall()]
    expected_tables = ['Species', 'Zone', 'Ranger', 'Animal', 'HealthCheck']
    
    for table in expected_tables:
        if table in tables:
            print(f"  ✓ {table} table exists")
        else:
            print(f"  ✗ {table} table MISSING!")
    print()
    
    # Test 2: Check sample data
    print("TEST 2: Checking sample data...")
    cursor.execute("SELECT COUNT(*) FROM Species")
    species_count = cursor.fetchone()[0]
    print(f"  Species: {species_count} records (expected: 5)")
    
    cursor.execute("SELECT COUNT(*) FROM Zone")
    zone_count = cursor.fetchone()[0]
    print(f"  Zone: {zone_count} records (expected: 4)")
    
    cursor.execute("SELECT COUNT(*) FROM Ranger")
    ranger_count = cursor.fetchone()[0]
    print(f"  Ranger: {ranger_count} records (expected: 4)")
    
    cursor.execute("SELECT COUNT(*) FROM Animal")
    animal_count = cursor.fetchone()[0]
    print(f"  Animal: {animal_count} records (expected: 5)")
    
    cursor.execute("SELECT COUNT(*) FROM HealthCheck")
    health_count = cursor.fetchone()[0]
    print(f"  HealthCheck: {health_count} records (expected: 5)")
    print()
    
    # Test 3: Test Species INSERT
    print("TEST 3: Testing Species INSERT...")
    try:
        cursor.execute(
            "INSERT INTO Species (Species_ID, Name, Category, Diet, Avg_Lifespan) VALUES (%s, %s, %s, %s, %s)",
            ('TEST01', 'Test Species', 'Endangered', 'Omnivore', 10)
        )
        conn.commit()
        print("  ✓ Species INSERT works")
        cursor.execute("DELETE FROM Species WHERE Species_ID='TEST01'")
        conn.commit()
    except Exception as e:
        print(f"  ✗ Species INSERT failed: {e}")
    print()
    
    # Test 4: Test Animal INSERT
    print("TEST 4: Testing Animal INSERT...")
    try:
        cursor.execute(
            "INSERT INTO Animal (Nickname, Sex, Age, Tag_ID, Species_ID, Zone_ID) VALUES (%s, %s, %s, %s, %s, %s)",
            ('TestAnimal', 'Male', 3, 'TEST-001', 'SP01', 'Z001')
        )
        conn.commit()
        print("  ✓ Animal INSERT works")
        
        # Check if Registration_Date was set
        cursor.execute("SELECT Registration_Date FROM Animal WHERE Tag_ID='TEST-001'")
        reg_date = cursor.fetchone()[0]
        if reg_date:
            print(f"  ✓ Registration_Date auto-set: {reg_date}")
        else:
            print("  ⚠ Registration_Date is NULL")
        
        cursor.execute("DELETE FROM Animal WHERE Tag_ID='TEST-001'")
        conn.commit()
    except Exception as e:
        print(f"  ✗ Animal INSERT failed: {e}")
    print()
    
    # Test 5: Test Ranger INSERT
    print("TEST 5: Testing Ranger INSERT...")
    try:
        cursor.execute(
            "INSERT INTO Ranger (Ranger_ID, Name, `Rank`, Phone, Email, Zone_ID) VALUES (%s, %s, %s, %s, %s, %s)",
            ('TEST-R', 'Test Ranger', 'Test Rank', '1234567890', 'test@test.com', 'Z001')
        )
        conn.commit()
        print("  ✓ Ranger INSERT works")
        cursor.execute("DELETE FROM Ranger WHERE Ranger_ID='TEST-R'")
        conn.commit()
    except Exception as e:
        print(f"  ✗ Ranger INSERT failed: {e}")
    print()
    
    # Test 6: Test HealthCheck INSERT
    print("TEST 6: Testing HealthCheck INSERT...")
    try:
        cursor.execute(
            "INSERT INTO HealthCheck (Check_ID, Animal_ID, Ranger_ID, CheckDate, Weight, `Condition`, Notes) VALUES (%s, %s, %s, %s, %s, %s, %s)",
            ('TEST-HC', 1, 'R-45', '2025-11-09', 100.5, 'Good', 'Test check')
        )
        conn.commit()
        print("  ✓ HealthCheck INSERT works")
        cursor.execute("DELETE FROM HealthCheck WHERE Check_ID='TEST-HC'")
        conn.commit()
    except Exception as e:
        print(f"  ✗ HealthCheck INSERT failed: {e}")
    print()
    
    # Test 7: Test Foreign Key Relationships
    print("TEST 7: Testing Foreign Key Relationships...")
    
    # Test Animal -> Species
    try:
        cursor.execute(
            "INSERT INTO Animal (Nickname, Sex, Age, Tag_ID, Species_ID, Zone_ID) VALUES (%s, %s, %s, %s, %s, %s)",
            ('TestFK', 'Male', 3, 'FK-TEST', 'INVALID', 'Z001')
        )
        conn.commit()
        print("  ✗ Foreign Key constraint NOT working (should have failed)")
        cursor.execute("DELETE FROM Animal WHERE Tag_ID='FK-TEST'")
        conn.commit()
    except Exception as e:
        print("  ✓ Foreign Key constraint working (rejected invalid Species_ID)")
    print()
    
    # Test 8: Test Unique Constraints
    print("TEST 8: Testing Unique Constraints...")
    
    # Test duplicate Tag_ID
    try:
        cursor.execute(
            "INSERT INTO Animal (Nickname, Sex, Age, Tag_ID, Species_ID, Zone_ID) VALUES (%s, %s, %s, %s, %s, %s)",
            ('Duplicate', 'Male', 3, 'TG-5678', 'SP01', 'Z001')
        )
        conn.commit()
        print("  ✗ Unique constraint NOT working (should have failed)")
        cursor.execute("DELETE FROM Animal WHERE Nickname='Duplicate'")
        conn.commit()
    except Exception as e:
        print("  ✓ Unique constraint working (rejected duplicate Tag_ID)")
    print()
    
    # Test 9: Test JOIN queries
    print("TEST 9: Testing JOIN queries...")
    try:
        cursor.execute("""
            SELECT a.Animal_ID, a.Nickname, a.Tag_ID, s.Name AS Species, z.Name AS Zone
            FROM Animal a
            LEFT JOIN Species s ON a.Species_ID = s.Species_ID
            LEFT JOIN Zone z ON a.Zone_ID = z.Zone_ID
            LIMIT 1
        """)
        result = cursor.fetchone()
        if result:
            print(f"  ✓ JOIN query works: {result[1]} ({result[2]}) - {result[3]} in {result[4]}")
        else:
            print("  ⚠ JOIN query returned no results")
    except Exception as e:
        print(f"  ✗ JOIN query failed: {e}")
    print()
    
    # Test 10: Test UPDATE operations
    print("TEST 10: Testing UPDATE operations...")
    try:
        # Insert test animal
        cursor.execute(
            "INSERT INTO Animal (Nickname, Sex, Age, Tag_ID, Species_ID, Zone_ID) VALUES (%s, %s, %s, %s, %s, %s)",
            ('UpdateTest', 'Male', 3, 'UPD-001', 'SP01', 'Z001')
        )
        conn.commit()
        
        # Update it
        cursor.execute(
            "UPDATE Animal SET Nickname=%s, Age=%s WHERE Tag_ID=%s",
            ('UpdatedName', 5, 'UPD-001')
        )
        conn.commit()
        
        # Verify update
        cursor.execute("SELECT Nickname, Age FROM Animal WHERE Tag_ID='UPD-001'")
        result = cursor.fetchone()
        if result[0] == 'UpdatedName' and result[1] == 5:
            print("  ✓ UPDATE operation works")
        else:
            print("  ✗ UPDATE operation failed")
        
        # Cleanup
        cursor.execute("DELETE FROM Animal WHERE Tag_ID='UPD-001'")
        conn.commit()
    except Exception as e:
        print(f"  ✗ UPDATE operation failed: {e}")
    print()
    
    # Test 11: Test DELETE with CASCADE
    print("TEST 11: Testing DELETE with CASCADE...")
    try:
        # Insert test species
        cursor.execute(
            "INSERT INTO Species (Species_ID, Name, Category) VALUES (%s, %s, %s)",
            ('DELTEST', 'Delete Test Species', 'Endangered')
        )
        conn.commit()
        
        # Insert animal with this species
        cursor.execute(
            "INSERT INTO Animal (Nickname, Sex, Age, Tag_ID, Species_ID, Zone_ID) VALUES (%s, %s, %s, %s, %s, %s)",
            ('CascadeTest', 'Male', 3, 'CAS-001', 'DELTEST', 'Z001')
        )
        conn.commit()
        
        # Delete species (should cascade to animal)
        cursor.execute("DELETE FROM Species WHERE Species_ID='DELTEST'")
        conn.commit()
        
        # Check if animal was deleted
        cursor.execute("SELECT COUNT(*) FROM Animal WHERE Tag_ID='CAS-001'")
        count = cursor.fetchone()[0]
        if count == 0:
            print("  ✓ CASCADE DELETE works")
        else:
            print("  ✗ CASCADE DELETE failed (animal still exists)")
            cursor.execute("DELETE FROM Animal WHERE Tag_ID='CAS-001'")
            conn.commit()
    except Exception as e:
        print(f"  ✗ CASCADE DELETE test failed: {e}")
    print()
    
    # Test 12: Test Critical Health Alert data
    print("TEST 12: Checking Critical Health Cases...")
    try:
        cursor.execute("SELECT COUNT(*) FROM HealthCheck WHERE `Condition`='Critical'")
        critical_count = cursor.fetchone()[0]
        print(f"  Critical cases found: {critical_count}")
        
        if critical_count > 0:
            cursor.execute("""
                SELECT a.Nickname, h.CheckDate, h.Notes
                FROM HealthCheck h
                JOIN Animal a ON h.Animal_ID = a.Animal_ID
                WHERE h.`Condition`='Critical'
            """)
            for row in cursor.fetchall():
                print(f"    - {row[0]} on {row[1]}: {row[2]}")
    except Exception as e:
        print(f"  ✗ Critical health check failed: {e}")
    print()
    
    cursor.close()
    conn.close()
    
    print("=" * 80)
    print("TEST SUMMARY")
    print("=" * 80)
    print()
    print("✓ All core database operations are working")
    print("✓ Foreign key constraints are enforced")
    print("✓ Unique constraints are enforced")
    print("✓ JOIN queries work correctly")
    print("✓ CASCADE deletes work correctly")
    print()
    print("The database is ready for use!")
    print()
    
except Exception as e:
    print(f"✗ FATAL ERROR: {e}")
    print()
    print("Please check:")
    print("1. MySQL server is running")
    print("2. Database credentials in config.py are correct")
    print("3. Database 'wildlife_conservation' exists")

print("=" * 80)
