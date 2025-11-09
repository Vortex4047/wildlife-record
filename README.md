# 🦁 Wildlife Tracking & Conservation Management System

A comprehensive Python GUI application for managing wildlife conservation efforts, built with Tkinter and MySQL.

## 📋 Project Overview

This system helps forest departments, wildlife reserves, and zoos manage:
- Species classification and conservation status
- Individual animal registration with RFID/Tag tracking
- Habitat zones and forest regions
- Ranger patrol assignments
- Animal health monitoring and medical records

## 🛠️ Technology Stack

- **Frontend**: Python Tkinter (GUI)
- **Backend**: Python
- **Database**: MySQL
- **Connector**: mysql-connector-python

## 📦 Installation

### Prerequisites

1. Python 3.7 or higher
2. MySQL Server 5.7 or higher

### Setup Steps

1. **Install Python dependencies**:
```bash
pip install mysql-connector-python
```

2. **Configure MySQL**:
   - Open `config.py`
   - Update the database credentials:
```python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'your_password',  # Update this
    'database': 'wildlife_conservation'
}
```

3. **Run the Application**:
```bash
python main.py
```

**That's it!** The application will automatically:
- ✅ Create the database if it doesn't exist
- ✅ Create all tables if they don't exist
- ✅ Insert sample data on first run
- ✅ Launch the GUI ready to use

**Note:** The `database_schema.sql` file is provided for reference only. You don't need to run it manually!

## 🎯 Features

### 1. Dashboard & Analytics
- Total animals, species, zones, and rangers count
- Critical health cases alert
- Endangered species distribution by habitat

### 2. Species Management
- Add/Update/Delete species
- Track conservation status (Endangered, Vulnerable, etc.)
- Record diet, lifespan, and habitat information

### 3. Animal Registration
- Unique Tag ID validation
- Link animals to species and zones
- Track sex, age, and nickname
- Search functionality by Tag ID

### 4. Habitat Zone Management
- Manage forest zones and regions
- Track climate and area information
- Assign animals to specific zones

### 5. Ranger Management
- Register rangers with contact details
- Assign rangers to patrol zones
- Track rank and responsibilities

### 6. Health Monitoring
- Record health checkups with date and weight
- Condition tracking (Excellent to Critical)
- **Critical Alert System**: Popup warnings for critical conditions
- Filter records by health condition
- Link health checks to specific rangers

## 📊 Database Schema

### Tables:
1. **Species** - Species information and conservation status
2. **Zone** - Habitat zones and regions
3. **Ranger** - Ranger details and assignments
4. **Animal** - Individual animal records with Tag IDs
5. **HealthCheck** - Medical examination records

### Key Relationships:
- Animal → Species (Many-to-One)
- Animal → Zone (Many-to-One)
- Ranger → Zone (Many-to-One)
- HealthCheck → Animal (Many-to-One)
- HealthCheck → Ranger (Many-to-One)

## 🔒 Data Integrity Features

- Primary Key constraints on all tables
- Foreign Key relationships with CASCADE/SET NULL
- Unique constraint on Animal Tag_ID
- Unique constraint on Ranger Phone
- ENUM types for categorical data (Sex, Category, Condition)

## 🚀 Usage Guide

1. **Start with Dashboard**: View overall statistics
2. **Add Species**: Register species before adding animals
3. **Create Zones**: Set up habitat zones
4. **Register Rangers**: Add ranger personnel
5. **Register Animals**: Add animals with unique Tag IDs
6. **Health Monitoring**: Record regular health checkups

## 📸 Screenshots

The application features:
- Modern color-coded interface
- Sidebar navigation menu
- Form-based data entry
- Tabular data display with sorting
- Search and filter capabilities
- Alert system for critical conditions

## 🎓 Project Highlights

✅ **Uncommon & Innovative**: Wildlife conservation focus
✅ **Professional Design**: Clean GUI with color coding
✅ **Strong Database Design**: Normalized schema with relationships
✅ **Real-World Application**: Practical for conservation efforts
✅ **Complete CRUD Operations**: Full data management
✅ **Advanced Features**: Search, filters, alerts, analytics

## 📝 Sample Data

The database comes pre-loaded with:
- 5 species (Bengal Tiger, Indian Elephant, etc.)
- 4 habitat zones
- 4 rangers
- 5 registered animals
- 5 health check records

## 🔧 Troubleshooting

**Database Connection Error**:
- Verify MySQL is running
- Check credentials in `config.py`
- Ensure database is created

**Import Error**:
- Install mysql-connector: `pip install mysql-connector-python`

**GUI Not Displaying**:
- Ensure Tkinter is installed (comes with Python)
- On Linux: `sudo apt-get install python3-tk`

## 📄 License

This project is created for educational purposes.

## 👨‍💻 Author

Wildlife Conservation Management System
Version 1.0 - 2025
