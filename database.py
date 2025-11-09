import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG

class Database:
    def __init__(self):
        self.connection = None
        
    def connect(self):
        """Establish database connection and create database/tables if needed"""
        try:
            # First connect without database to create it if needed
            temp_config = DB_CONFIG.copy()
            db_name = temp_config.pop('database')
            
            temp_conn = mysql.connector.connect(**temp_config)
            cursor = temp_conn.cursor()
            
            # Create database if it doesn't exist
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
            cursor.execute(f"USE {db_name}")
            
            # Create tables if they don't exist
            self._create_tables(cursor)
            
            # IMPORTANT: Commit all changes before closing
            temp_conn.commit()
            
            cursor.close()
            temp_conn.close()
            
            # Now connect to the database
            self.connection = mysql.connector.connect(**DB_CONFIG)
            if self.connection.is_connected():
                return True
        except Error as e:
            print(f"Error connecting to MySQL: {e}")
            return False
    
    def _create_tables(self, cursor):
        """Create all tables if they don't exist"""
        
        # Species Table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Species (
                Species_ID VARCHAR(10) PRIMARY KEY,
                Name VARCHAR(100) NOT NULL,
                Category ENUM('Endangered', 'Vulnerable', 'Near Threatened', 
                             'Least Concern', 'Critically Endangered') NOT NULL,
                Diet VARCHAR(50),
                Avg_Lifespan INT,
                Habitat VARCHAR(100),
                Conservation_Status VARCHAR(100)
            )
        """)
        
        # Zone Table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Zone (
                Zone_ID VARCHAR(10) PRIMARY KEY,
                Name VARCHAR(100) NOT NULL,
                Region VARCHAR(100),
                Climate VARCHAR(100),
                Area_SqKm DECIMAL(10,2)
            )
        """)
        
        # Ranger Table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Ranger (
                Ranger_ID VARCHAR(10) PRIMARY KEY,
                Name VARCHAR(100) NOT NULL,
                `Rank` VARCHAR(50),
                Phone VARCHAR(15) UNIQUE,
                Email VARCHAR(100),
                Zone_ID VARCHAR(10),
                FOREIGN KEY (Zone_ID) REFERENCES Zone(Zone_ID) ON DELETE SET NULL
            )
        """)
        
        # Animal Table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Animal (
                Animal_ID INT AUTO_INCREMENT PRIMARY KEY,
                Nickname VARCHAR(100),
                Sex ENUM('Male', 'Female', 'Unknown') NOT NULL DEFAULT 'Unknown',
                Age INT,
                Tag_ID VARCHAR(20) UNIQUE NOT NULL,
                Species_ID VARCHAR(10),
                Zone_ID VARCHAR(10),
                Registration_Date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (Species_ID) REFERENCES Species(Species_ID) ON DELETE CASCADE,
                FOREIGN KEY (Zone_ID) REFERENCES Zone(Zone_ID) ON DELETE SET NULL
            )
        """)
        
        # HealthCheck Table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS HealthCheck (
                Check_ID VARCHAR(10) PRIMARY KEY,
                Animal_ID INT NOT NULL,
                Ranger_ID VARCHAR(10),
                CheckDate DATE NOT NULL,
                Weight DECIMAL(10,2),
                `Condition` ENUM('Excellent', 'Good', 'Fair', 'Poor', 'Critical') NOT NULL,
                Notes TEXT,
                FOREIGN KEY (Animal_ID) REFERENCES Animal(Animal_ID) ON DELETE CASCADE,
                FOREIGN KEY (Ranger_ID) REFERENCES Ranger(Ranger_ID) ON DELETE SET NULL
            )
        """)
        
        # Insert sample data if tables are empty
        cursor.execute("SELECT COUNT(*) FROM Species")
        if cursor.fetchone()[0] == 0:
            self._insert_sample_data(cursor)
    
    def _insert_sample_data(self, cursor):
        """Insert sample data for demonstration"""
        
        # Insert Species
        species_data = [
            ('SP01', 'Bengal Tiger', 'Endangered', 'Carnivore', 18, 'Tropical Forest', 'Protected'),
            ('SP02', 'Indian Elephant', 'Endangered', 'Herbivore', 60, 'Grasslands', 'Protected'),
            ('SP03', 'Asiatic Lion', 'Endangered', 'Carnivore', 16, 'Dry Forest', 'Protected'),
            ('SP04', 'Snow Leopard', 'Vulnerable', 'Carnivore', 15, 'Mountain', 'Protected'),
            ('SP05', 'One-horned Rhinoceros', 'Vulnerable', 'Herbivore', 40, 'Wetlands', 'Protected')
        ]
        cursor.executemany(
            "INSERT INTO Species VALUES (%s, %s, %s, %s, %s, %s, %s)",
            species_data
        )
        
        # Insert Zones
        zone_data = [
            ('Z001', 'Kanha Grasslands', 'Central India', 'Tropical Forest', 940.00),
            ('Z002', 'Ranthambore Reserve', 'Rajasthan', 'Dry Deciduous', 392.00),
            ('Z003', 'Kaziranga Wetlands', 'Assam', 'Tropical Wetland', 858.00),
            ('Z004', 'Gir Forest', 'Gujarat', 'Dry Forest', 1412.00)
        ]
        cursor.executemany(
            "INSERT INTO Zone VALUES (%s, %s, %s, %s, %s)",
            zone_data
        )
        
        # Insert Rangers
        ranger_data = [
            ('R-45', 'Suresh Meena', 'Senior Ranger', '9876543210', 'suresh@wildlife.in', 'Z001'),
            ('R-46', 'Priya Sharma', 'Ranger', '9876543211', 'priya@wildlife.in', 'Z002'),
            ('R-47', 'Ravi Kumar', 'Chief Ranger', '9876543212', 'ravi@wildlife.in', 'Z003'),
            ('R-48', 'Anjali Desai', 'Ranger', '9876543213', 'anjali@wildlife.in', 'Z004')
        ]
        cursor.executemany(
            "INSERT INTO Ranger (Ranger_ID, Name, `Rank`, Phone, Email, Zone_ID) VALUES (%s, %s, %s, %s, %s, %s)",
            ranger_data
        )
        
        # Insert Animals
        animal_data = [
            ('Sheru', 'Male', 5, 'TG-5678', 'SP01', 'Z001'),
            ('Rani', 'Female', 8, 'TG-5679', 'SP01', 'Z002'),
            ('Gajraj', 'Male', 25, 'EL-1001', 'SP02', 'Z003'),
            ('Simba', 'Male', 6, 'LN-2001', 'SP03', 'Z004'),
            ('Maya', 'Female', 4, 'SL-3001', 'SP04', 'Z001')
        ]
        # Insert Animals (Registration_Date will use default CURRENT_TIMESTAMP)
        for animal in animal_data:
            cursor.execute(
                "INSERT INTO Animal (Nickname, Sex, Age, Tag_ID, Species_ID, Zone_ID) VALUES (%s, %s, %s, %s, %s, %s)",
                animal
            )
        
        # Insert Health Checks
        health_data = [
            ('HC095', 1, 'R-45', '2025-11-10', 220.00, 'Critical', 'Injury treated and bandaged'),
            ('HC096', 2, 'R-46', '2025-11-08', 180.00, 'Good', 'Routine checkup - healthy'),
            ('HC097', 3, 'R-47', '2025-11-09', 4500.00, 'Excellent', 'Annual health screening passed'),
            ('HC098', 4, 'R-48', '2025-11-07', 190.00, 'Good', 'Vaccination completed'),
            ('HC099', 5, 'R-45', '2025-11-06', 55.00, 'Fair', 'Minor respiratory issue - monitoring')
        ]
        cursor.executemany(
            "INSERT INTO HealthCheck (Check_ID, Animal_ID, Ranger_ID, CheckDate, Weight, `Condition`, Notes) VALUES (%s, %s, %s, %s, %s, %s, %s)",
            health_data
        )
    
    def disconnect(self):
        """Close database connection"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
    
    def execute_query(self, query, params=None):
        """Execute INSERT, UPDATE, DELETE queries"""
        try:
            cursor = self.connection.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            self.connection.commit()
            return True
        except Error as e:
            print(f"Error executing query: {e}")
            return False
        finally:
            cursor.close()
    
    def fetch_all(self, query, params=None):
        """Fetch all results from SELECT query"""
        try:
            cursor = self.connection.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            result = cursor.fetchall()
            return result
        except Error as e:
            print(f"Error fetching data: {e}")
            return []
        finally:
            cursor.close()
    
    def fetch_one(self, query, params=None):
        """Fetch single result from SELECT query"""
        try:
            cursor = self.connection.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            result = cursor.fetchone()
            return result
        except Error as e:
            print(f"Error fetching data: {e}")
            return None
        finally:
            cursor.close()
