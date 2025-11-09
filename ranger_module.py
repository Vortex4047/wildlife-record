import tkinter as tk
from tkinter import ttk, messagebox

class RangerModule:
    def __init__(self, parent, db):
        self.parent = parent
        self.db = db
        self.create_ui()
    
    def create_ui(self):
        # Title
        title = tk.Label(self.parent, text="👮 Ranger Management", 
                        font=('Arial', 20, 'bold'), bg='#ecf0f1')
        title.pack(pady=20)
        
        # Form Frame
        form_frame = tk.LabelFrame(self.parent, text="Add/Update Ranger", 
                                  font=('Arial', 12, 'bold'), bg='#ecf0f1')
        form_frame.pack(fill='x', padx=20, pady=10)
        
        # Form fields
        tk.Label(form_frame, text="Ranger ID:", bg='#ecf0f1').grid(row=0, column=0, padx=10, pady=5, sticky='e')
        self.ranger_id = tk.Entry(form_frame, width=30)
        self.ranger_id.grid(row=0, column=1, padx=10, pady=5)
        
        tk.Label(form_frame, text="Name:", bg='#ecf0f1').grid(row=0, column=2, padx=10, pady=5, sticky='e')
        self.name = tk.Entry(form_frame, width=30)
        self.name.grid(row=0, column=3, padx=10, pady=5)
        
        tk.Label(form_frame, text="Rank:", bg='#ecf0f1').grid(row=1, column=0, padx=10, pady=5, sticky='e')
        self.rank = tk.Entry(form_frame, width=30)
        self.rank.grid(row=1, column=1, padx=10, pady=5)
        
        tk.Label(form_frame, text="Phone:", bg='#ecf0f1').grid(row=1, column=2, padx=10, pady=5, sticky='e')
        self.phone = tk.Entry(form_frame, width=30)
        self.phone.grid(row=1, column=3, padx=10, pady=5)
        
        tk.Label(form_frame, text="Email:", bg='#ecf0f1').grid(row=2, column=0, padx=10, pady=5, sticky='e')
        self.email = tk.Entry(form_frame, width=30)
        self.email.grid(row=2, column=1, padx=10, pady=5)
        
        tk.Label(form_frame, text="Assigned Zone:", bg='#ecf0f1').grid(row=2, column=2, padx=10, pady=5, sticky='e')
        self.zone = ttk.Combobox(form_frame, width=28, state='readonly')
        self.zone.grid(row=2, column=3, padx=10, pady=5)
        self.load_zones()
        
        # Buttons
        btn_frame = tk.Frame(form_frame, bg='#ecf0f1')
        btn_frame.grid(row=3, column=0, columnspan=4, pady=10)
        
        tk.Button(btn_frame, text="Add Ranger", command=self.add_ranger,
                 bg='#27ae60', fg='white', font=('Arial', 10, 'bold'), width=15).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Update Ranger", command=self.update_ranger,
                 bg='#3498db', fg='white', font=('Arial', 10, 'bold'), width=15).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Delete Ranger", command=self.delete_ranger,
                 bg='#e74c3c', fg='white', font=('Arial', 10, 'bold'), width=15).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Clear Form", command=self.clear_form,
                 bg='#95a5a6', fg='white', font=('Arial', 10, 'bold'), width=15).pack(side='left', padx=5)
        
        # Table Frame
        table_frame = tk.LabelFrame(self.parent, text="Rangers List", 
                                   font=('Arial', 12, 'bold'), bg='#ecf0f1')
        table_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Treeview
        columns = ('Ranger ID', 'Name', 'Rank', 'Phone', 'Email', 'Assigned Zone')
        self.tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=10)
        
        widths = [100, 150, 120, 120, 180, 150]
        for col, width in zip(columns, widths):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=width)
        
        scrollbar = ttk.Scrollbar(table_frame, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        self.tree.bind('<ButtonRelease-1>', self.on_select)
        
        self.load_data()
    
    def load_zones(self):
        query = "SELECT Zone_ID, Name FROM Zone"
        results = self.db.fetch_all(query)
        self.zone_dict = {f"{row[0]} - {row[1]}": row[0] for row in results}
        self.zone['values'] = list(self.zone_dict.keys())
    
    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        query = """SELECT r.Ranger_ID, r.Name, r.`Rank`, r.Phone, r.Email, z.Name
                   FROM Ranger r
                   LEFT JOIN Zone z ON r.Zone_ID = z.Zone_ID"""
        results = self.db.fetch_all(query)
        
        for row in results:
            self.tree.insert('', 'end', values=row)
    
    def add_ranger(self):
        if not self.ranger_id.get() or not self.name.get():
            messagebox.showwarning("Input Error", "Ranger ID and Name are required!")
            return
        
        query = """INSERT INTO Ranger (Ranger_ID, Name, `Rank`, Phone, Email, Zone_ID) 
                   VALUES (%s, %s, %s, %s, %s, %s)"""
        params = (self.ranger_id.get(), self.name.get(), self.rank.get(),
                 self.phone.get(), self.email.get(),
                 self.zone_dict.get(self.zone.get()) if self.zone.get() else None)
        
        if self.db.execute_query(query, params):
            messagebox.showinfo("Success", "Ranger added successfully!")
            self.clear_form()
            self.load_data()
        else:
            messagebox.showerror("Error", "Failed to add ranger!")
    
    def update_ranger(self):
        if not self.ranger_id.get():
            messagebox.showwarning("Input Error", "Please select a ranger to update!")
            return
        
        query = """UPDATE Ranger SET Name=%s, `Rank`=%s, Phone=%s, Email=%s, 
                   Zone_ID=%s WHERE Ranger_ID=%s"""
        params = (self.name.get(), self.rank.get(), self.phone.get(), self.email.get(),
                 self.zone_dict.get(self.zone.get()) if self.zone.get() else None,
                 self.ranger_id.get())
        
        if self.db.execute_query(query, params):
            messagebox.showinfo("Success", "Ranger updated successfully!")
            self.clear_form()
            self.load_data()
        else:
            messagebox.showerror("Error", "Failed to update ranger!")
    
    def delete_ranger(self):
        if not self.ranger_id.get():
            messagebox.showwarning("Input Error", "Please select a ranger to delete!")
            return
        
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this ranger?"):
            query = "DELETE FROM Ranger WHERE Ranger_ID=%s"
            if self.db.execute_query(query, (self.ranger_id.get(),)):
                messagebox.showinfo("Success", "Ranger deleted successfully!")
                self.clear_form()
                self.load_data()
            else:
                messagebox.showerror("Error", "Failed to delete ranger!")
    
    def on_select(self, event):
        selected = self.tree.selection()
        if selected:
            values = self.tree.item(selected[0])['values']
            self.ranger_id.delete(0, 'end')
            self.ranger_id.insert(0, values[0])
            self.name.delete(0, 'end')
            self.name.insert(0, values[1])
            self.rank.delete(0, 'end')
            self.rank.insert(0, values[2] if values[2] else '')
            self.phone.delete(0, 'end')
            self.phone.insert(0, values[3] if values[3] else '')
            self.email.delete(0, 'end')
            self.email.insert(0, values[4] if values[4] else '')
            
            # Set zone
            for key, val in self.zone_dict.items():
                if values[5] and values[5] in key:
                    self.zone.set(key)
                    break
    
    def clear_form(self):
        self.ranger_id.delete(0, 'end')
        self.name.delete(0, 'end')
        self.rank.delete(0, 'end')
        self.phone.delete(0, 'end')
        self.email.delete(0, 'end')
        self.zone.set('')
