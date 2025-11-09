-- Wildlife Tracking & Conservation Management System
-- Database Schema with all tables and relationships
--
-- ⚠️ NOTE: You don't need to run this file manually!
-- The application automatically creates the database and tables when you run main.py
-- This file is provided for reference and documentation purposes only.
--
-- If you want to manually create the database, you can run this file:
-- mysql -u root -p < database_schema.sql

CREATE DATABASE IF NOT EXISTS wildlife_conservation;
USE wildlife_conservation;

-- 1. Species Management Table
CREATE TABLE Species (
    Species_ID VARCHAR(10) PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    Category ENUM('Endangered', 'Vulnerable', 'Near Threatened', 'Least Concern', 'Critically Endangered') NOT NULL,
    Diet VARCHAR(50),
    Avg_Lifespan INT,
    Habitat VARCHAR(100),
    Conservation_Status VARCHAR(100)
);

-- 2. Forest Zone / Habitat Table
CREATE TABLE Zone (
    Zone_ID VARCHAR(10) PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    Region VARCHAR(100),
    Climate VARCHAR(100),
    Area_SqKm DECIMAL(10,2)
);

-- 3. Ranger Management Table
CREATE TABLE Ranger (
    Ranger_ID VARCHAR(10) PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    Rank VARCHAR(50),
    Phone VARCHAR(15) UNIQUE,
    Email VARCHAR(100),
    Zone_ID VARCHAR(10),
    FOREIGN KEY (Zone_ID) REFERENCES Zone(Zone_ID) ON DELETE SET NULL
);

-- 4. Animal Registration Table
CREATE TABLE Animal (
    Animal_ID INT AUTO_INCREMENT PRIMARY KEY,
    Nickname VARCHAR(100),
    Sex ENUM('Male', 'Female', 'Unknown') NOT NULL,
    Age INT,
    Tag_ID VARCHAR(20) UNIQUE NOT NULL,
    Species_ID VARCHAR(10),
    Zone_ID VARCHAR(10),
    Registration_Date DATE DEFAULT (CURRENT_DATE),
    FOREIGN KEY (Species_ID) REFERENCES Species(Species_ID) ON DELETE CASCADE,
    FOREIGN KEY (Zone_ID) REFERENCES Zone(Zone_ID) ON DELETE SET NULL
);

-- 5. Health Check Reports Table
CREATE TABLE HealthCheck (
    Check_ID VARCHAR(10) PRIMARY KEY,
    Animal_ID INT NOT NULL,
    Ranger_ID VARCHAR(10),
    CheckDate DATE NOT NULL,
    Weight DECIMAL(10,2),
    Condition ENUM('Excellent', 'Good', 'Fair', 'Poor', 'Critical') NOT NULL,
    Notes TEXT,
    FOREIGN KEY (Animal_ID) REFERENCES Animal(Animal_ID) ON DELETE CASCADE,
    FOREIGN KEY (Ranger_ID) REFERENCES Ranger(Ranger_ID) ON DELETE SET NULL
);

-- Sample Data Insertion

-- Insert Species
INSERT INTO Species VALUES 
('SP01', 'Bengal Tiger', 'Endangered', 'Carnivore', 18, 'Tropical Forest', 'Protected'),
('SP02', 'Indian Elephant', 'Endangered', 'Herbivore', 60, 'Grasslands', 'Protected'),
('SP03', 'Asiatic Lion', 'Endangered', 'Carnivore', 16, 'Dry Forest', 'Protected'),
('SP04', 'Snow Leopard', 'Vulnerable', 'Carnivore', 15, 'Mountain', 'Protected'),
('SP05', 'One-horned Rhinoceros', 'Vulnerable', 'Herbivore', 40, 'Wetlands', 'Protected');

-- Insert Zones
INSERT INTO Zone VALUES 
('Z001', 'Kanha Grasslands', 'Central India', 'Tropical Forest', 940.00),
('Z002', 'Ranthambore Reserve', 'Rajasthan', 'Dry Deciduous', 392.00),
('Z003', 'Kaziranga Wetlands', 'Assam', 'Tropical Wetland', 858.00),
('Z004', 'Gir Forest', 'Gujarat', 'Dry Forest', 1412.00);

-- Insert Rangers
INSERT INTO Ranger VALUES 
('R-45', 'Suresh Meena', 'Senior Ranger', '9876543210', 'suresh@wildlife.in', 'Z001'),
('R-46', 'Priya Sharma', 'Ranger', '9876543211', 'priya@wildlife.in', 'Z002'),
('R-47', 'Ravi Kumar', 'Chief Ranger', '9876543212', 'ravi@wildlife.in', 'Z003'),
('R-48', 'Anjali Desai', 'Ranger', '9876543213', 'anjali@wildlife.in', 'Z004');

-- Insert Animals
INSERT INTO Animal (Nickname, Sex, Age, Tag_ID, Species_ID, Zone_ID) VALUES 
('Sheru', 'Male', 5, 'TG-5678', 'SP01', 'Z001'),
('Rani', 'Female', 8, 'TG-5679', 'SP01', 'Z002'),
('Gajraj', 'Male', 25, 'EL-1001', 'SP02', 'Z003'),
('Simba', 'Male', 6, 'LN-2001', 'SP03', 'Z004'),
('Maya', 'Female', 4, 'SL-3001', 'SP04', 'Z001');

-- Insert Health Checks
INSERT INTO HealthCheck VALUES 
('HC095', 1, 'R-45', '2025-11-10', 220.00, 'Critical', 'Injury treated and bandaged'),
('HC096', 2, 'R-46', '2025-11-08', 180.00, 'Good', 'Routine checkup - healthy'),
('HC097', 3, 'R-47', '2025-11-09', 4500.00, 'Excellent', 'Annual health screening passed'),
('HC098', 4, 'R-48', '2025-11-07', 190.00, 'Good', 'Vaccination completed'),
('HC099', 5, 'R-45', '2025-11-06', 55.00, 'Fair', 'Minor respiratory issue - monitoring');
