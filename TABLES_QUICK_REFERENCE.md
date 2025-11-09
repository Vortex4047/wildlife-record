# 📊 Tables Quick Reference Guide
## Wildlife Conservation Management System

---

## 📋 All Tables at a Glance

| # | Table Name | Purpose | Primary Key | Foreign Keys | Records |
|---|------------|---------|-------------|--------------|---------|
| 1 | Species | Species classification | Species_ID | None | 5 |
| 2 | Zone | Habitat zones | Zone_ID | None | 4 |
| 3 | Ranger | Ranger management | Ranger_ID | Zone_ID | 4 |
| 4 | Animal | Animal registration | Animal_ID | Species_ID, Zone_ID | 5 |
| 5 | HealthCheck | Health records | Check_ID | Animal_ID, Ranger_ID | 5 |

---

## 1️⃣ SPECIES Table

### Quick Info
- **Purpose:** Store species information and conservation status
- **Primary Key:** Species_ID (VARCHAR)
- **Foreign Keys:** None (Parent table)
- **Sample Records:** 5

### Column Details
```
┌─────────────────────┬──────────────┬─────────────┬──────────────────────┐
│ Column              │ Type         │ Constraints │ Description          │
├─────────────────────┼──────────────┼─────────────┼──────────────────────┤
│ Species_ID          │ VARCHAR(10)  │ PK          │ Unique ID (SP01)     │
│ Name                │ VARCHAR(100) │ NOT NULL    │ Species name         │
│ Category            │ ENUM         │ NOT NULL    │ Conservation status  │
│ Diet                │ VARCHAR(50)  │ -           │ Dietary type         │
│ Avg_Lifespan        │ INT          │ -           │ Lifespan in years    │
│ Habitat             │ VARCHAR(100) │ -           │ Natural habitat      │
│ Conservation_Status │ VARCHAR(100) │ -           │ Protection status    │
└─────────────────────┴──────────────┴─────────────┴──────────────────────┘
```

### Sample Data
```sql
SP01 | Bengal Tiger           | Endangered | Carnivore | 18 | Tropical Forest
SP02 | Indian Elephant        | Endangered | Herbivore | 60 | Grasslands
SP03 | Asiatic Lion           | Endangered | Carnivore | 16 | Dry Forest
SP04 | Snow Leopard           | Vulnerable | Carnivore | 15 | Mountain
SP05 | One-horned Rhinoceros  | Vulnerable | Herbivore | 40 | Wetlands
```

### Relationships
- **→ Animal** (1:M) - One species has many animals

---

## 2️⃣ ZONE Table

### Quick Info
- **Purpose:** Store habitat zone information
- **Primary Key:** Zone_ID (VARCHAR)
- **Foreign Keys:** None (Parent table)
- **Sample Records:** 4

### Column Details
```
┌─────────────┬──────────────┬─────────────┬──────────────────────┐
│ Column      │ Type         │ Constraints │ Description          │
├─────────────┼──────────────┼─────────────┼──────────────────────┤
│ Zone_ID     │ VARCHAR(10)  │ PK          │ Unique ID (Z001)     │
│ Name        │ VARCHAR(100) │ NOT NULL    │ Zone name            │
│ Region      │ VARCHAR(100) │ -           │ Geographic region    │
│ Climate     │ VARCHAR(100) │ -           │ Climate type         │
│ Area_SqKm   │ DECIMAL(10,2)│ -           │ Area in sq km        │
└─────────────┴──────────────┴─────────────┴──────────────────────┘
```

### Sample Data
```sql
Z001 | Kanha Grasslands    | Central India | Tropical Forest  | 940.00
Z002 | Ranthambore Reserve | Rajasthan     | Dry Deciduous    | 392.00
Z003 | Kaziranga Wetlands  | Assam         | Tropical Wetland | 858.00
Z004 | Gir Forest          | Gujarat       | Dry Forest       | 1412.00
```

### Relationships
- **→ Animal** (1:M) - One zone contains many animals
- **→ Ranger** (1:M) - One zone has many rangers

---

## 3️⃣ RANGER Table

### Quick Info
- **Purpose:** Store ranger information and assignments
- **Primary Key:** Ranger_ID (VARCHAR)
- **Foreign Keys:** Zone_ID → Zone
- **Sample Records:** 4

### Column Details
```
┌───────────┬──────────────┬─────────────┬──────────────────────────┐
│ Column    │ Type         │ Constraints │ Description              │
├───────────┼──────────────┼─────────────┼──────────────────────────┤
│ Ranger_ID │ VARCHAR(10)  │ PK          │ Unique ID (R-45)         │
│ Name      │ VARCHAR(100) │ NOT NULL    │ Ranger name              │
│ Rank      │ VARCHAR(50)  │ -           │ Job rank                 │
│ Phone     │ VARCHAR(15)  │ UNIQUE      │ Phone number (unique)    │
│ Email     │ VARCHAR(100) │ -           │ Email address            │
│ Zone_ID   │ VARCHAR(10)  │ FK          │ Assigned zone            │
└───────────┴──────────────┴─────────────┴──────────────────────────┘
```

### Foreign Key Details
```
Zone_ID → Zone(Zone_ID)
  └─ ON DELETE SET NULL (ranger kept if zone deleted)
```

### Sample Data
```sql
R-45 | Suresh Meena | Senior Ranger | 9876543210 | suresh@wildlife.in | Z001
R-46 | Priya Sharma | Ranger        | 9876543211 | priya@wildlife.in  | Z002
R-47 | Ravi Kumar   | Chief Ranger  | 9876543212 | ravi@wildlife.in   | Z003
R-48 | Anjali Desai | Ranger        | 9876543213 | anjali@wildlife.in | Z004
```

### Relationships
- **← Zone** (M:1) - Many rangers assigned to one zone
- **→ HealthCheck** (1:M) - One ranger conducts many health checks

---

## 4️⃣ ANIMAL Table

### Quick Info
- **Purpose:** Store individual animal registration records
- **Primary Key:** Animal_ID (INT AUTO_INCREMENT)
- **Foreign Keys:** Species_ID → Species, Zone_ID → Zone
- **Sample Records:** 5

### Column Details
```
┌───────────────────┬──────────────┬─────────────────┬──────────────────────┐
│ Column            │ Type         │ Constraints     │ Description          │
├───────────────────┼──────────────┼─────────────────┼──────────────────────┤
│ Animal_ID         │ INT          │ PK, AUTO_INC    │ Auto-generated ID    │
│ Nickname          │ VARCHAR(100) │ -               │ Animal nickname      │
│ Sex               │ ENUM         │ NOT NULL        │ Male/Female/Unknown  │
│ Age               │ INT          │ -               │ Age in years         │
│ Tag_ID            │ VARCHAR(20)  │ UNIQUE, NOT NULL│ RFID tag (unique)    │
│ Species_ID        │ VARCHAR(10)  │ FK              │ Species reference    │
│ Zone_ID           │ VARCHAR(10)  │ FK              │ Current zone         │
│ Registration_Date │ DATE         │ DEFAULT TODAY   │ Registration date    │
└───────────────────┴──────────────┴─────────────────┴──────────────────────┘
```

### Foreign Key Details
```
Species_ID → Species(Species_ID)
  └─ ON DELETE CASCADE (animal deleted if species deleted)

Zone_ID → Zone(Zone_ID)
  └─ ON DELETE SET NULL (animal kept if zone deleted)
```

### Sample Data
```sql
1 | Sheru  | Male   | 5  | TG-5678 | SP01 | Z001 | 2025-11-09
2 | Rani   | Female | 8  | TG-5679 | SP01 | Z002 | 2025-11-09
3 | Gajraj | Male   | 25 | EL-1001 | SP02 | Z003 | 2025-11-09
4 | Simba  | Male   | 6  | LN-2001 | SP03 | Z004 | 2025-11-09
5 | Maya   | Female | 4  | SL-3001 | SP04 | Z001 | 2025-11-09
```

### Relationships
- **← Species** (M:1) - Many animals belong to one species
- **← Zone** (M:1) - Many animals live in one zone
- **→ HealthCheck** (1:M) - One animal has many health checks

---

## 5️⃣ HEALTHCHECK Table

### Quick Info
- **Purpose:** Store animal health examination records
- **Primary Key:** Check_ID (VARCHAR)
- **Foreign Keys:** Animal_ID → Animal, Ranger_ID → Ranger
- **Sample Records:** 5

### Column Details
```
┌───────────┬──────────────┬─────────────┬──────────────────────────┐
│ Column    │ Type         │ Constraints │ Description              │
├───────────┼──────────────┼─────────────┼──────────────────────────┤
│ Check_ID  │ VARCHAR(10)  │ PK          │ Unique ID (HC095)        │
│ Animal_ID │ INT          │ FK, NOT NULL│ Animal being examined    │
│ Ranger_ID │ VARCHAR(10)  │ FK          │ Ranger conducting check  │
│ CheckDate │ DATE         │ NOT NULL    │ Examination date         │
│ Weight    │ DECIMAL(10,2)│ -           │ Weight in kg             │
│ Condition │ ENUM         │ NOT NULL    │ Health condition         │
│ Notes     │ TEXT         │ -           │ Additional notes         │
└───────────┴──────────────┴─────────────┴──────────────────────────┘
```

### Foreign Key Details
```
Animal_ID → Animal(Animal_ID)
  └─ ON DELETE CASCADE (health record deleted if animal deleted)

Ranger_ID → Ranger(Ranger_ID)
  └─ ON DELETE SET NULL (health record kept if ranger deleted)
```

### Sample Data
```sql
HC095 | 1 | R-45 | 2025-11-10 | 220.00  | Critical  | Injury treated and bandaged
HC096 | 2 | R-46 | 2025-11-08 | 180.00  | Good      | Routine checkup - healthy
HC097 | 3 | R-47 | 2025-11-09 | 4500.00 | Excellent | Annual health screening passed
HC098 | 4 | R-48 | 2025-11-07 | 190.00  | Good      | Vaccination completed
HC099 | 5 | R-45 | 2025-11-06 | 55.00   | Fair      | Minor respiratory issue
```

### Relationships
- **← Animal** (M:1) - Many health checks for one animal
- **← Ranger** (M:1) - Many health checks by one ranger

---

## 🔑 Primary Keys Summary

| Table | Primary Key | Type | Auto-Generated? |
|-------|-------------|------|-----------------|
| Species | Species_ID | VARCHAR(10) | ❌ Manual (SP01, SP02...) |
| Zone | Zone_ID | VARCHAR(10) | ❌ Manual (Z001, Z002...) |
| Ranger | Ranger_ID | VARCHAR(10) | ❌ Manual (R-45, R-46...) |
| Animal | Animal_ID | INT | ✅ AUTO_INCREMENT (1, 2, 3...) |
| HealthCheck | Check_ID | VARCHAR(10) | ❌ Manual (HC095, HC096...) |

---

## 🔗 Foreign Keys Summary

### Animal Table
| FK Column | References | On Delete | Purpose |
|-----------|-----------|-----------|---------|
| Species_ID | Species(Species_ID) | CASCADE | Link to species |
| Zone_ID | Zone(Zone_ID) | SET NULL | Link to habitat |

### Ranger Table
| FK Column | References | On Delete | Purpose |
|-----------|-----------|-----------|---------|
| Zone_ID | Zone(Zone_ID) | SET NULL | Zone assignment |

### HealthCheck Table
| FK Column | References | On Delete | Purpose |
|-----------|-----------|-----------|---------|
| Animal_ID | Animal(Animal_ID) | CASCADE | Link to animal |
| Ranger_ID | Ranger(Ranger_ID) | SET NULL | Link to ranger |

---

## 🔒 Unique Constraints

| Table | Column | Purpose |
|-------|--------|---------|
| Animal | Tag_ID | Each animal must have unique RFID/Tag ID |
| Ranger | Phone | Each ranger must have unique phone number |

---

## 📊 ENUM Values

### Animal.Sex
- Male
- Female
- Unknown

### Species.Category
- Endangered
- Vulnerable
- Near Threatened
- Least Concern
- Critically Endangered

### HealthCheck.Condition
- Excellent
- Good
- Fair
- Poor
- Critical

---

## 🔄 Relationship Cardinality

```
Species (1) ──────► (M) Animal
Zone (1) ──────────► (M) Animal
Zone (1) ──────────► (M) Ranger
Animal (1) ────────► (M) HealthCheck
Ranger (1) ────────► (M) HealthCheck
```

**Legend:**
- (1) = One
- (M) = Many
- ──► = Has relationship

---

## 🎯 Common Queries

### Get all animals with species and zone
```sql
SELECT a.Animal_ID, a.Nickname, a.Tag_ID, 
       s.Name AS Species, z.Name AS Zone
FROM Animal a
LEFT JOIN Species s ON a.Species_ID = s.Species_ID
LEFT JOIN Zone z ON a.Zone_ID = z.Zone_ID;
```

### Get health checks with animal and ranger
```sql
SELECT h.Check_ID, a.Nickname, r.Name AS Ranger, 
       h.CheckDate, h.Condition
FROM HealthCheck h
JOIN Animal a ON h.Animal_ID = a.Animal_ID
LEFT JOIN Ranger r ON h.Ranger_ID = r.Ranger_ID;
```

### Count animals by species
```sql
SELECT s.Name, COUNT(a.Animal_ID) AS Count
FROM Species s
LEFT JOIN Animal a ON s.Species_ID = a.Species_ID
GROUP BY s.Species_ID, s.Name;
```

### Find critical health cases
```sql
SELECT a.Nickname, a.Tag_ID, h.CheckDate, h.Notes
FROM HealthCheck h
JOIN Animal a ON h.Animal_ID = a.Animal_ID
WHERE h.Condition = 'Critical';
```

---

## 📈 Database Statistics

| Metric | Value |
|--------|-------|
| Total Tables | 5 |
| Parent Tables (no FK) | 2 (Species, Zone) |
| Child Tables (with FK) | 3 (Ranger, Animal, HealthCheck) |
| Total Primary Keys | 5 |
| Total Foreign Keys | 5 |
| Total Unique Constraints | 2 |
| Total ENUM Types | 3 |
| Total Sample Records | 23 |

---

## ✅ Data Integrity Rules

### Enforced by Database
- ✅ Primary keys prevent duplicate records
- ✅ Foreign keys maintain referential integrity
- ✅ Unique constraints prevent duplicate Tag IDs and Phone numbers
- ✅ NOT NULL constraints ensure required data
- ✅ ENUM types restrict values to valid options
- ✅ CASCADE deletes remove dependent records
- ✅ SET NULL preserves records when parent deleted

### Enforced by Application
- ✅ Tag ID uniqueness validation before insert
- ✅ Critical health condition alerts
- ✅ Form field validation
- ✅ Confirmation dialogs for deletions

---

## 🎓 For Academic Reports

### Key Points to Mention

1. **Normalization:** Database is in 3NF
2. **Relationships:** 5 foreign key relationships
3. **Constraints:** Primary keys, foreign keys, unique constraints
4. **Data Types:** VARCHAR, INT, DECIMAL, DATE, TEXT, ENUM
5. **Referential Integrity:** CASCADE and SET NULL actions
6. **Sample Data:** 23 records across 5 tables
7. **Auto-increment:** Animal_ID for automatic ID generation

---

**Document Version:** 1.0
**Last Updated:** November 2025
**Total Tables:** 5
**Total Relationships:** 5
