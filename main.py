import tkinter as tk
from tkinter import ttk, messagebox
from database import Database
from species_module import SpeciesModule
from animal_module import AnimalModule
from zone_module import ZoneModule
from ranger_module import RangerModule
from health_module import HealthModule
from dashboard import Dashboard

class WildlifeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Wildlife Tracking & Conservation Management System")
        self.root.geometry("1200x700")
        self.root.configure(bg='#2c3e50')
        
        # Database connection
        self.db = Database()
        if not self.db.connect():
            messagebox.showerror("Database Error", "Failed to connect to database!")
            self.root.destroy()
            return
        
        # Header
        header = tk.Frame(root, bg='#27ae60', height=80)
        header.pack(fill='x')
        
        title = tk.Label(header, text="🦁 Wildlife Conservation Management System", 
                        font=('Arial', 24, 'bold'), bg='#27ae60', fg='white')
        title.pack(pady=20)
        
        # Main container
        main_container = tk.Frame(root, bg='#2c3e50')
        main_container.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Sidebar
        sidebar = tk.Frame(main_container, bg='#34495e', width=200)
        sidebar.pack(side='left', fill='y', padx=(0, 10))
        
        # Content area
        self.content_frame = tk.Frame(main_container, bg='#ecf0f1')
        self.content_frame.pack(side='right', fill='both', expand=True)
        
        # Menu buttons
        self.create_menu_button(sidebar, "📊 Dashboard", self.show_dashboard)
        self.create_menu_button(sidebar, "🦁 Species Management", self.show_species)
        self.create_menu_button(sidebar, "🐾 Animal Registration", self.show_animals)
        self.create_menu_button(sidebar, "🌳 Habitat Zones", self.show_zones)
        self.create_menu_button(sidebar, "👮 Ranger Management", self.show_rangers)
        self.create_menu_button(sidebar, "🏥 Health Reports", self.show_health)
        
        tk.Label(sidebar, text="", bg='#34495e').pack(expand=True)
        
        exit_btn = tk.Button(sidebar, text="❌ Exit", command=self.exit_app,
                            bg='#e74c3c', fg='white', font=('Arial', 12, 'bold'),
                            relief='flat', cursor='hand2', pady=10)
        exit_btn.pack(fill='x', padx=10, pady=10)
        
        # Show dashboard by default
        self.show_dashboard()
    
    def create_menu_button(self, parent, text, command):
        btn = tk.Button(parent, text=text, command=command,
                       bg='#34495e', fg='white', font=('Arial', 11),
                       relief='flat', cursor='hand2', anchor='w',
                       padx=20, pady=15)
        btn.pack(fill='x', padx=5, pady=2)
        
        def on_enter(e):
            btn.config(bg='#27ae60')
        def on_leave(e):
            btn.config(bg='#34495e')
        
        btn.bind('<Enter>', on_enter)
        btn.bind('<Leave>', on_leave)
    
    def clear_content(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()
    
    def show_dashboard(self):
        self.clear_content()
        Dashboard(self.content_frame, self.db)
    
    def show_species(self):
        self.clear_content()
        SpeciesModule(self.content_frame, self.db)
    
    def show_animals(self):
        self.clear_content()
        AnimalModule(self.content_frame, self.db)
    
    def show_zones(self):
        self.clear_content()
        ZoneModule(self.content_frame, self.db)
    
    def show_rangers(self):
        self.clear_content()
        RangerModule(self.content_frame, self.db)
    
    def show_health(self):
        self.clear_content()
        HealthModule(self.content_frame, self.db)
    
    def exit_app(self):
        if messagebox.askyesno("Exit", "Are you sure you want to exit?"):
            self.db.disconnect()
            self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = WildlifeApp(root)
    root.mainloop()
