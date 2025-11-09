import tkinter as tk
from tkinter import ttk, messagebox

class ZoneModule:
    def __init__(self, parent, db):
        self.parent = parent
        self.db = db
        self.create_ui()
    
    def create_ui(self):
        # Title
        title = tk.Label(self.parent, text="🌳 Habitat Zone Management", 
                        font=('Arial', 20, 'bold'), bg='#ecf0f1')
        title.pack(pady=20)
        
        # Form Frame
        form_frame = tk.LabelFrame(self.parent, text="Add/Update Zone", 
                                  font=('Arial', 12, 'bold'), bg='#ecf0f1')
        form_frame.pack(fill='x', padx=20, pady=10)
        
        # Form fields
        tk.Label(form_frame, text="Zone ID:", bg='#ecf0f1').grid(row=0, column=0, padx=10, pady=5, sticky='e')
        self.zone_id = tk.Entry(form_frame, width=30)
        self.zone_id.grid(row=0, column=1, padx=10, pady=5)
        
        tk.Label(form_frame, text="Name:", bg='#ecf0f1').grid(row=0, column=2, padx=10, pady=5, sticky='e')
        self.name = tk.Entry(form_frame, width=30)
        self.name.grid(row=0, column=3, padx=10, pady=5)
        
        tk.Label(form_frame, text="Region:", bg='#ecf0f1').grid(row=1, column=0, padx=10, pady=5, sticky='e')
        self.region = tk.Entry(form_frame, width=30)
        self.region.grid(row=1, column=1, padx=10, pady=5)
        
        tk.Label(form_frame, text="Climate:", bg='#ecf0f1').grid(row=1, column=2, padx=10, pady=5, sticky='e')
        self.climate = tk.Entry(form_frame, width=30)
        self.climate.grid(row=1, column=3, padx=10, pady=5)
        
        tk.Label(form_frame, text="Area (Sq Km):", bg='#ecf0f1').grid(row=2, column=0, padx=10, pady=5, sticky='e')
        self.area = tk.Entry(form_frame, width=30)
        self.area.grid(row=2, column=1, padx=10, pady=5)
        
        # Buttons
        btn_frame = tk.Frame(form_frame, bg='#ecf0f1')
        btn_frame.grid(row=3, column=0, columnspan=4, pady=10)
        
        tk.Button(btn_frame, text="Add Zone", command=self.add_zone,
                 bg='#27ae60', fg='white', font=('Arial', 10, 'bold'), width=15).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Update Zone", command=self.update_zone,
                 bg='#3498db', fg='white', font=('Arial', 10, 'bold'), width=15).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Delete Zone", command=self.delete_zone,
                 bg='#e74c3c', fg='white', font=('Arial', 10, 'bold'), width=15).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Clear Form", command=self.clear_form,
                 bg='#95a5a6', fg='white', font=('Arial', 10, 'bold'), width=15).pack(side='left', padx=5)
        
        # Table Frame
        table_frame = tk.LabelFrame(self.parent, text="Habitat Zones", 
                                   font=('Arial', 12, 'bold'), bg='#ecf0f1')
        table_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Treeview
        columns = ('Zone ID', 'Name', 'Region', 'Climate', 'Area (Sq Km)')
        self.tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=10)
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=200)
        
        scrollbar = ttk.Scrollbar(table_frame, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        self.tree.bind('<ButtonRelease-1>', self.on_select)
        
        self.load_data()
    
    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        query = "SELECT * FROM Zone"
        results = self.db.fetch_all(query)
        
        for row in results:
            self.tree.insert('', 'end', values=row)
    
    def add_zone(self):
        if not self.zone_id.get() or not self.name.get():
            messagebox.showwarning("Input Error", "Zone ID and Name are required!")
            return
        
        query = """INSERT INTO Zone (Zone_ID, Name, Region, Climate, Area_SqKm) 
                   VALUES (%s, %s, %s, %s, %s)"""
        params = (self.zone_id.get(), self.name.get(), self.region.get(),
                 self.climate.get(), self.area.get() or None)
        
        if self.db.execute_query(query, params):
            messagebox.showinfo("Success", "Zone added successfully!")
            self.clear_form()
            self.load_data()
        else:
            messagebox.showerror("Error", "Failed to add zone!")
    
    def update_zone(self):
        if not self.zone_id.get():
            messagebox.showwarning("Input Error", "Please select a zone to update!")
            return
        
        query = """UPDATE Zone SET Name=%s, Region=%s, Climate=%s, 
                   Area_SqKm=%s WHERE Zone_ID=%s"""
        params = (self.name.get(), self.region.get(), self.climate.get(),
                 self.area.get() or None, self.zone_id.get())
        
        if self.db.execute_query(query, params):
            messagebox.showinfo("Success", "Zone updated successfully!")
            self.clear_form()
            self.load_data()
        else:
            messagebox.showerror("Error", "Failed to update zone!")
    
    def delete_zone(self):
        if not self.zone_id.get():
            messagebox.showwarning("Input Error", "Please select a zone to delete!")
            return
        
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this zone?"):
            query = "DELETE FROM Zone WHERE Zone_ID=%s"
            if self.db.execute_query(query, (self.zone_id.get(),)):
                messagebox.showinfo("Success", "Zone deleted successfully!")
                self.clear_form()
                self.load_data()
            else:
                messagebox.showerror("Error", "Failed to delete zone!")
    
    def on_select(self, event):
        selected = self.tree.selection()
        if selected:
            values = self.tree.item(selected[0])['values']
            self.zone_id.delete(0, 'end')
            self.zone_id.insert(0, values[0])
            self.name.delete(0, 'end')
            self.name.insert(0, values[1])
            self.region.delete(0, 'end')
            self.region.insert(0, values[2] if values[2] else '')
            self.climate.delete(0, 'end')
            self.climate.insert(0, values[3] if values[3] else '')
            self.area.delete(0, 'end')
            self.area.insert(0, values[4] if values[4] else '')
    
    def clear_form(self):
        self.zone_id.delete(0, 'end')
        self.name.delete(0, 'end')
        self.region.delete(0, 'end')
        self.climate.delete(0, 'end')
        self.area.delete(0, 'end')
