import tkinter as tk
from tkinter import ttk

class Dashboard:
    def __init__(self, parent, db):
        self.parent = parent
        self.db = db
        self.create_dashboard()
    
    def create_dashboard(self):
        # Title
        title = tk.Label(self.parent, text="Dashboard & Analytics", 
                        font=('Arial', 20, 'bold'), bg='#ecf0f1')
        title.pack(pady=20)
        
        # Stats container
        stats_frame = tk.Frame(self.parent, bg='#ecf0f1')
        stats_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Get statistics
        total_animals = self.db.fetch_one("SELECT COUNT(*) FROM Animal")[0]
        total_species = self.db.fetch_one("SELECT COUNT(*) FROM Species")[0]
        total_zones = self.db.fetch_one("SELECT COUNT(*) FROM Zone")[0]
        total_rangers = self.db.fetch_one("SELECT COUNT(*) FROM Ranger")[0]
        critical_animals = self.db.fetch_one(
            "SELECT COUNT(*) FROM HealthCheck WHERE `Condition`='Critical'"
        )[0]
        
        # Create stat cards
        self.create_stat_card(stats_frame, "Total Animals", total_animals, '#3498db', 0, 0)
        self.create_stat_card(stats_frame, "Species Tracked", total_species, '#9b59b6', 0, 1)
        self.create_stat_card(stats_frame, "Habitat Zones", total_zones, '#27ae60', 1, 0)
        self.create_stat_card(stats_frame, "Rangers", total_rangers, '#f39c12', 1, 1)
        self.create_stat_card(stats_frame, "⚠️ Critical Cases", critical_animals, '#e74c3c', 2, 0)
        
        # Endangered species list
        endangered_frame = tk.LabelFrame(stats_frame, text="Endangered Species Count by Habitat",
                                        font=('Arial', 12, 'bold'), bg='#ecf0f1', fg='#2c3e50')
        endangered_frame.grid(row=2, column=1, padx=10, pady=10, sticky='nsew')
        
        query = """
            SELECT z.Name, COUNT(a.Animal_ID) as count
            FROM Zone z
            LEFT JOIN Animal a ON z.Zone_ID = a.Zone_ID
            LEFT JOIN Species s ON a.Species_ID = s.Species_ID
            WHERE s.Category IN ('Endangered', 'Critically Endangered')
            GROUP BY z.Zone_ID, z.Name
        """
        results = self.db.fetch_all(query)
        
        for i, (zone, count) in enumerate(results):
            tk.Label(endangered_frame, text=f"{zone}: {count} animals",
                    font=('Arial', 10), bg='#ecf0f1', anchor='w').pack(fill='x', padx=10, pady=5)
        
        # Configure grid weights
        for i in range(3):
            stats_frame.grid_rowconfigure(i, weight=1)
        for i in range(2):
            stats_frame.grid_columnconfigure(i, weight=1)
    
    def create_stat_card(self, parent, title, value, color, row, col):
        card = tk.Frame(parent, bg=color, relief='raised', bd=2)
        card.grid(row=row, column=col, padx=10, pady=10, sticky='nsew')
        
        tk.Label(card, text=title, font=('Arial', 14), bg=color, fg='white').pack(pady=(20, 5))
        tk.Label(card, text=str(value), font=('Arial', 32, 'bold'), bg=color, fg='white').pack(pady=(5, 20))
