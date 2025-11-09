# 🗄️ Database Design Documentation
## Wildlife Conservation Management System

---

## 📊 Entity-Relationship (ER) Diagram

### Visual Representation

```
┌─────────────────┐
│     SPECIES     │
│─────────────────│
│ Species_ID (PK) │◄─────────┐
│ Name            │          │
│ Category        │          │
│ Diet            │          │
│ Avg_Lifespan    │          │
│ Habitat         │          │
│ Conservation_   │          │
│   Status        │          │
└─────────────────┘          │
                             │
                             │    (Many-to-One)
                             │ BELONGS TO
                             │
┌─────────────────┐          │
│      ZONE       │          │
│─────────────────│          │
│ Zone_ID (PK)    │◄─────┐   │
│ Name            │      │   │
│ Region          │      │   │
│ Climate         │      │   │
│ Area_SqKm       │      │   │
└─────────────────┘      │   │
                         │   │
                         │   │
        (Many-to-One)    │   │
        ASSIGNED TO      │   │
                         │   │
┌─────────────────┐      │   │
│     RANGER      │      │   │
│─────────────────│      │   │
│ Ranger_ID (PK)  │      │   │
│ Name            │      │   │
│ Rank            │      │   │
│ Phone (UNIQUE)  │      │   │
│ Email           │      │   │
│ Zone_ID (FK)    │──────┘   │
└─────────────────┘          │
        │                    │
        │                    │
        │ (Many-to-One)      │
        │ CONDUCTED BY       │
        │                    │
        │          ┌─────────────────┐
        │          │     ANIMAL      │
        │          │─────────────────│
        │          │ Animal_ID (PK)  │
        │          │ Nickname        │
        │          │ Sex             │
        │          │ Age             │
        │          │ Tag_ID (UNIQUE) │
        │          │ Species_ID (FK) │─────┘
        │          │ Zone_ID (FK)    │──────┐
        │          │ Registration_   │      │
        │          │   Date          │      │
        │          └─────────────────┘      │
        │                    │              │
        │                    │              │
        │                    │ (One-to-Many)│
        │                    │ HAS          │
        │                    │              │
        │          ┌─────────▼───────┐      │
        │          │  HEALTHCHECK    │      │
        │          │─────────────────│      │
        │          │ Check_ID (PK)   │      │
        └──────────┤ Animal_ID (FK)  │      │
                   │ Ranger_ID (FK)  │      │
                   │ CheckDate       │      │
                   │ Weight          │      │
                   │ Condition       │      │
                   │ Notes           │      │
                   └─────────────────┘      │
                                            │
                   (Many-to-One)            │
                   LIVES IN                 │
                                            │
                   ┌────────────────────────┘
                   │
                   └──────► ZONE
```

---

## 📋 Detailed Table Specifications

### 1️⃣ SPECIES Table

**Purpose:** Stores information about different wildlife species and their conservation status.

**Table Structure:**
```sql
CREATE TABLE Species (
    Species_ID VARCHAR(10) PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    Category ENUM('Endangered', 'Vulnerable', 'Near Threatened', 
                  'Least Concern', 'Critically Endangered') NOT NULL,
    Diet VARCHAR(50),
    Avg_Lifespan INT,
    Habitat VARCHAR(100),
    Conservation_Status VARCHAR(100)
);
```

**Columns:**

| Column Name | Data Type | Constraints | Description |
|------------|-----------|-------------|-------------|
| Species_ID | VARCHAR(10) | PRIMARY KEY | Unique identifier for species (e.g., SP01) |
| Name | VARCHAR(100) | NOT NULL | Species name (e.g., Bengal Tiger) |
| Category | ENUM | NOT NULL | Conservation category |
| Diet | VARCHAR(50) | - | Dietary classification (Carnivore, Herbivore) |
| Avg_Lifespan | INT | - | Average lifespan in years |
| Habitat | VARCHAR(100) | - | Natural habitat type |
| Conservation_Status | VARCHAR(100) | - | Protection status |

**Keys:**
- **Primary Key:** Species_ID
- **Foreign Keys:** None (Parent table)

**Sample Data:**
```
SP01 | Bengal Tiger | Endangered | Carnivore | 18 | Tropical Forest | Protected
SP02 | Indian Elephant | Endangered | Herbivore | 60 | Grasslands | Protected
SP03 | Asiatic Lion | Endangered | Carnivore | 16 | Dry Forest | Protected
```

---

### 2️⃣ ZONE Table

**Purpose:** Stores information about habitat zones and forest regions.

**Table Structure:**
```sql
CREATE TABLE Zone (
    Zone_ID VARCHAR(10) PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    Region VARCHAR(100),
    Climate VARCHAR(100),
    Area_SqKm DECIMAL(10,2)
);
```

**Columns:**

| Column Name | Data Type | Constraints | Description |
|------------|-----------|-------------|-------------|
| Zone_ID | VARCHAR(10) | PRIMARY KEY | Unique identifier for zone (e.g., Z001) |
| Name | VARCHAR(100) | NOT NULL | Zone name (e.g., Kanha Grasslands) |
| Region | VARCHAR(100) | - | Geographic region |
| Climate | VARCHAR(100) | - | Climate type |
| Area_SqKm | DECIMAL(10,2) | - | Area in square kilometers |

**Keys:**
- **Primary Key:** Zone_ID
- **Foreign Keys:** None (Parent table)

**Sample Data:**
```
Z001 | Kanha Grasslands | Central India | Tropical Forest | 940.00
Z002 | Ranthambore Reserve | Rajasthan | Dry Deciduous | 392.00
Z003 | Kaziranga Wetlands | Assam | Tropical Wetland | 858.00
```

---

### 3️⃣ RANGER Table

**Purpose:** Stores information about rangers and their zone assignments.

**Table Structure:**
```sql
CREATE TABLE Ranger (
    Ranger_ID VARCHAR(10) PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    Rank VARCHAR(50),
    Phone VARCHAR(15) UNIQUE,
    Email VARCHAR(100),
    Zone_ID VARCHAR(10),
    FOREIGN KEY (Zone_ID) REFERENCES Zone(Zone_ID) ON DELETE SET NULL
);
```

**Columns:**

| Column Name | Data Type | Constraints | Description |
|------------|-----------|-------------|-------------|
| Ranger_ID | VARCHAR(10) | PRIMARY KEY | Unique identifier for ranger (e.g., R-45) |
| Name | VARCHAR(100) | NOT NULL | Ranger's full name |
| Rank | VARCHAR(50) | - | Job rank/position |
| Phone | VARCHAR(15) | UNIQUE | Contact phone number (must be unique) |
| Email | VARCHAR(100) | - | Email address |
| Zone_ID | VARCHAR(10) | FOREIGN KEY | Assigned zone (references Zone table) |

**Keys:**
- **Primary Key:** Ranger_ID
- **Foreign Keys:** 
  - Zone_ID → Zone(Zone_ID) [ON DELETE SET NULL]
- **Unique Constraints:** Phone

**Relationships:**
- **Many-to-One** with Zone (Many rangers can be assigned to one zone)

**Sample Data:**
```
R-45 | Suresh Meena | Senior Ranger | 9876543210 | suresh@wildlife.in | Z001
R-46 | Priya Sharma | Ranger | 9876543211 | priya@wildlife.in | Z002
R-47 | Ravi Kumar | Chief Ranger | 9876543212 | ravi@wildlife.in | Z003
```

---

### 4️⃣ ANIMAL Table

**Purpose:** Stores individual animal registration records with unique Tag IDs.

**Table Structure:**
```sql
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
```

**Columns:**

| Column Name | Data Type | Constraints | Description |
|------------|-----------|-------------|-------------|
| Animal_ID | INT | PRIMARY KEY, AUTO_INCREMENT | Unique identifier (auto-generated) |
| Nickname | VARCHAR(100) | - | Animal's nickname (optional) |
| Sex | ENUM | NOT NULL | Gender (Male/Female/Unknown) |
| Age | INT | - | Age in years |
| Tag_ID | VARCHAR(20) | UNIQUE, NOT NULL | RFID/Tag identifier (must be unique) |
| Species_ID | VARCHAR(10) | FOREIGN KEY | Species reference |
| Zone_ID | VARCHAR(10) | FOREIGN KEY | Current habitat zone |
| Registration_Date | DATE | DEFAULT CURRENT_DATE | Date of registration |

**Keys:**
- **Primary Key:** Animal_ID (Auto-increment)
- **Foreign Keys:**
  - Species_ID → Species(Species_ID) [ON DELETE CASCADE]
  - Zone_ID → Zone(Zone_ID) [ON DELETE SET NULL]
- **Unique Constraints:** Tag_ID

**Relationships:**
- **Many-to-One** with Species (Many animals belong to one species)
- **Many-to-One** with Zone (Many animals live in one zone)

**Sample Data:**
```
1 | Sheru | Male | 5 | TG-5678 | SP01 | Z001 | 2025-11-09
2 | Rani | Female | 8 | TG-5679 | SP01 | Z002 | 2025-11-09
3 | Gajraj | Male | 25 | EL-1001 | SP02 | Z003 | 2025-11-09
```

---

### 5️⃣ HEALTHCHECK Table

**Purpose:** Stores animal health examination records and medical history.

**Table Structure:**
```sql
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
```

**Columns:**

| Column Name | Data Type | Constraints | Description |
|------------|-----------|-------------|-------------|
| Check_ID | VARCHAR(10) | PRIMARY KEY | Unique identifier for health check (e.g., HC095) |
| Animal_ID | INT | FOREIGN KEY, NOT NULL | Animal being examined |
| Ranger_ID | VARCHAR(10) | FOREIGN KEY | Ranger who conducted check |
| CheckDate | DATE | NOT NULL | Date of examination |
| Weight | DECIMAL(10,2) | - | Animal weight in kg |
| Condition | ENUM | NOT NULL | Health condition status |
| Notes | TEXT | - | Additional observations |

**Keys:**
- **Primary Key:** Check_ID
- **Foreign Keys:**
  - Animal_ID → Animal(Animal_ID) [ON DELETE CASCADE]
  - Ranger_ID → Ranger(Ranger_ID) [ON DELETE SET NULL]

**Relationships:**
- **Many-to-One** with Animal (Many health checks for one animal)
- **Many-to-One** with Ranger (Many health checks by one ranger)

**Sample Data:**
```
HC095 | 1 | R-45 | 2025-11-10 | 220.00 | Critical | Injury treated and bandaged
HC096 | 2 | R-46 | 2025-11-08 | 180.00 | Good | Routine checkup - healthy
HC097 | 3 | R-47 | 2025-11-09 | 4500.00 | Excellent | Annual health screening passed
```

---

## 🔑 Primary Keys Summary

| Table | Primary Key | Type | Description |
|-------|-------------|------|-------------|
| Species | Species_ID | VARCHAR(10) | Manual entry (e.g., SP01) |
| Zone | Zone_ID | VARCHAR(10) | Manual entry (e.g., Z001) |
| Ranger | Ranger_ID | VARCHAR(10) | Manual entry (e.g., R-45) |
| Animal | Animal_ID | INT AUTO_INCREMENT | Auto-generated sequential number |
| HealthCheck | Check_ID | VARCHAR(10) | Manual entry (e.g., HC095) |

---

## 🔗 Foreign Keys Summary

### Animal Table Foreign Keys

| Foreign Key | References | On Delete Action | Description |
|------------|-----------|------------------|-------------|
| Species_ID | Species(Species_ID) | CASCADE | If species deleted, all animals of that species are deleted |
| Zone_ID | Zone(Zone_ID) | SET NULL | If zone deleted, animal's zone is set to NULL |

### Ranger Table Foreign Keys

| Foreign Key | References | On Delete Action | Description |
|------------|-----------|------------------|-------------|
| Zone_ID | Zone(Zone_ID) | SET NULL | If zone deleted, ranger's assignment is set to NULL |

### HealthCheck Table Foreign Keys

| Foreign Key | References | On Delete Action | Description |
|------------|-----------|------------------|-------------|
| Animal_ID | Animal(Animal_ID) | CASCADE | If animal deleted, all its health records are deleted |
| Ranger_ID | Ranger(Ranger_ID) | SET NULL | If ranger deleted, health check ranger is set to NULL |

---

## 🔄 Relationship Cardinality

### One-to-Many Relationships

1. **Species → Animal** (1:M)
   - One species can have many animals
   - Each animal belongs to exactly one species

2. **Zone → Animal** (1:M)
   - One zone can contain many animals
   - Each animal lives in one zone (or none)

3. **Zone → Ranger** (1:M)
   - One zone can have many rangers assigned
   - Each ranger is assigned to one zone (or none)

4. **Animal → HealthCheck** (1:M)
   - One animal can have many health checks
   - Each health check is for exactly one animal

5. **Ranger → HealthCheck** (1:M)
   - One ranger can conduct many health checks
   - Each health check is conducted by one ranger (or none)

---

## 🎯 Referential Integrity Rules

### CASCADE Delete Rules

**Species → Animal:**
- When a species is deleted, all animals of that species are automatically deleted
- Reason: An animal cannot exist without a species classification

**Animal → HealthCheck:**
- When an animal is deleted, all its health records are automatically deleted
- Reason: Health records are meaningless without the animal

### SET NULL Delete Rules

**Zone → Animal:**
- When a zone is deleted, animals in that zone have Zone_ID set to NULL
- Reason: Animals can exist without a zone assignment (temporary holding)

**Zone → Ranger:**
- When a zone is deleted, rangers assigned to that zone have Zone_ID set to NULL
- Reason: Rangers can exist without zone assignment (unassigned status)

**Ranger → HealthCheck:**
- When a ranger is deleted, health checks by that ranger have Ranger_ID set to NULL
- Reason: Health records should be preserved even if ranger leaves

---

## 🔒 Unique Constraints

| Table | Column | Purpose |
|-------|--------|---------|
| Animal | Tag_ID | Ensures each animal has a unique RFID/Tag identifier |
| Ranger | Phone | Ensures each ranger has a unique phone number |

---

## ✅ Data Integrity Features

### 1. Primary Key Constraints
- Ensures each record is uniquely identifiable
- Prevents duplicate records
- Enables efficient indexing

### 2. Foreign Key Constraints
- Maintains referential integrity
- Prevents orphaned records
- Enforces valid relationships

### 3. ENUM Data Types
- **Sex:** Male, Female, Unknown
- **Category:** Endangered, Vulnerable, Near Threatened, Least Concern, Critically Endangered
- **Condition:** Excellent, Good, Fair, Poor, Critical
- Ensures only valid values are entered

### 4. NOT NULL Constraints
- Species: Name, Category
- Zone: Name
- Ranger: Name
- Animal: Sex, Tag_ID
- HealthCheck: Animal_ID, CheckDate, Condition

### 5. UNIQUE Constraints
- Animal.Tag_ID: Prevents duplicate RFID tags
- Ranger.Phone: Prevents duplicate phone numbers

### 6. AUTO_INCREMENT
- Animal.Animal_ID: Automatically generates sequential IDs

### 7. DEFAULT Values
- Animal.Registration_Date: Defaults to current date

---

## 📊 Normalization Analysis

### First Normal Form (1NF) ✅
- All attributes contain atomic values
- No repeating groups
- Each column contains single values

### Second Normal Form (2NF) ✅
- Meets 1NF requirements
- No partial dependencies
- All non-key attributes depend on entire primary key

### Third Normal Form (3NF) ✅
- Meets 2NF requirements
- No transitive dependencies
- Non-key attributes depend only on primary key

**Example:**
- Animal table doesn't store Species Name (would be transitive dependency)
- Instead, it stores Species_ID and joins to Species table
- This eliminates redundancy and update anomalies

---

## 🎨 ER Diagram Notation Legend

```
┌─────────────┐
│   ENTITY    │  = Table/Entity
└─────────────┘

─────────────── = Relationship line

◄───────────── = Foreign Key reference (arrow points to parent)

(1:M) = One-to-Many relationship
(M:1) = Many-to-One relationship

PK = Primary Key
FK = Foreign Key
UNIQUE = Unique constraint
```

---

## 📈 Database Statistics

| Metric | Count |
|--------|-------|
| Total Tables | 5 |
| Total Primary Keys | 5 |
| Total Foreign Keys | 5 |
| Total Unique Constraints | 2 |
| Total ENUM Types | 3 |
| Parent Tables (no FK) | 2 (Species, Zone) |
| Child Tables (with FK) | 3 (Ranger, Animal, HealthCheck) |

---

## 🔍 Query Examples Using Relationships

### Example 1: Get all animals with their species and zone
```sql
SELECT a.Animal_ID, a.Nickname, a.Tag_ID, s.Name AS Species, z.Name AS Zone
FROM Animal a
LEFT JOIN Species s ON a.Species_ID = s.Species_ID
LEFT JOIN Zone z ON a.Zone_ID = z.Zone_ID;
```

### Example 2: Get health checks with animal and ranger details
```sql
SELECT h.Check_ID, a.Nickname, r.Name AS Ranger, h.CheckDate, h.Condition
FROM HealthCheck h
JOIN Animal a ON h.Animal_ID = a.Animal_ID
LEFT JOIN Ranger r ON h.Ranger_ID = r.Ranger_ID;
```

### Example 3: Count endangered animals per zone
```sql
SELECT z.Name, COUNT(a.Animal_ID) AS Endangered_Count
FROM Zone z
LEFT JOIN Animal a ON z.Zone_ID = a.Zone_ID
LEFT JOIN Species s ON a.Species_ID = s.Species_ID
WHERE s.Category = 'Endangered'
GROUP BY z.Zone_ID, z.Name;
```

---

**Document Version:** 1.0
**Last Updated:** November 2025
**Database Version:** MySQL 5.7+
