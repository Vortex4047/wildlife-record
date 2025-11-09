import tkinter as tk
from tkinter import ttk, messagebox

class AnimalModule:
    def __init__(self, parent, db):
        self.parent = parent
        self.db = db
        self.create_ui()
    
    def create_ui(self):
        # Title
        title = tk.Label(self.parent, text="🐾 Animal Registration", 
                        font=('Arial', 20, 'bold'), bg='#ecf0f1')
        title.pack(pady=20)
        
        # Form Frame
        form_frame = tk.LabelFrame(self.parent, text="Register/Update Animal", 
                                  font=('Arial', 12, 'bold'), bg='#ecf0f1')
        form_frame.pack(fill='x', padx=20, pady=10)
        
        # Form fields
        tk.Label(form_frame, text="Animal ID:", bg='#ecf0f1').grid(row=0, column=0, padx=10, pady=5, sticky='e')
        self.animal_id = tk.Entry(form_frame, width=30, state='readonly')
        self.animal_id.grid(row=0, column=1, padx=10, pady=5)
        
        tk.Label(form_frame, text="Nickname:", bg='#ecf0f1').grid(row=0, column=2, padx=10, pady=5, sticky='e')
        self.nickname = tk.Entry(form_frame, width=30)
        self.nickname.grid(row=0, column=3, padx=10, pady=5)
        
        tk.Label(form_frame, text="Tag ID:", bg='#ecf0f1').grid(row=1, column=0, padx=10, pady=5, sticky='e')
        self.tag_id = tk.Entry(form_frame, width=30)
        self.tag_id.grid(row=1, column=1, padx=10, pady=5)
        
        tk.Label(form_frame, text="Sex:", bg='#ecf0f1').grid(row=1, column=2, padx=10, pady=5, sticky='e')
        sex_frame = tk.Frame(form_frame, bg='#ecf0f1')
        sex_frame.grid(row=1, column=3, padx=10, pady=5, sticky='w')
        self.sex = tk.StringVar(value='Male')
        tk.Radiobutton(sex_frame, text='Male', variable=self.sex, value='Male', bg='#ecf0f1').pack(side='left')
        tk.Radiobutton(sex_frame, text='Female', variable=self.sex, value='Female', bg='#ecf0f1').pack(side='left')
        tk.Radiobutton(sex_frame, text='Unknown', variable=self.sex, value='Unknown', bg='#ecf0f1').pack(side='left')
        
        tk.Label(form_frame, text="Age:", bg='#ecf0f1').grid(row=2, column=0, padx=10, pady=5, sticky='e')
        self.age = tk.Entry(form_frame, width=30)
        self.age.grid(row=2, column=1, padx=10, pady=5)
        
        tk.Label(form_frame, text="Species:", bg='#ecf0f1').grid(row=2, column=2, padx=10, pady=5, sticky='e')
        self.species = ttk.Combobox(form_frame, width=28, state='readonly')
        self.species.grid(row=2, column=3, padx=10, pady=5)
        self.load_species()
        
        tk.Label(form_frame, text="Zone:", bg='#ecf0f1').grid(row=3, column=0, padx=10, pady=5, sticky='e')
        self.zone = ttk.Combobox(form_frame, width=28, state='readonly')
        self.zone.grid(row=3, column=1, padx=10, pady=5)
        self.load_zones()
        
        # Buttons
        btn_frame = tk.Frame(form_frame, bg='#ecf0f1')
        btn_frame.grid(row=4, column=0, columnspan=4, pady=10)
        
        tk.Button(btn_frame, text="Register Animal", command=self.add_animal,
                 bg='#27ae60', fg='white', font=('Arial', 10, 'bold'), width=15).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Update Animal", command=self.update_animal,
                 bg='#3498db', fg='white', font=('Arial', 10, 'bold'), width=15).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Delete Animal", command=self.delete_animal,
                 bg='#e74c3c', fg='white', font=('Arial', 10, 'bold'), width=15).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Clear Form", command=self.clear_form,
                 bg='#95a5a6', fg='white', font=('Arial', 10, 'bold'), width=15).pack(side='left', padx=5)
        
        # Search Frame
        search_frame = tk.Frame(self.parent, bg='#ecf0f1')
        search_frame.pack(fill='x', padx=20, pady=5)
        
        tk.Label(search_frame, text="Search by Tag ID:", bg='#ecf0f1', font=('Arial', 10)).pack(side='left', padx=5)
        self.search_entry = tk.Entry(search_frame, width=30)
        self.search_entry.pack(side='left', padx=5)
        tk.Button(search_frame, text="Search", command=self.search_animal,
                 bg='#9b59b6', fg='white', font=('Arial', 10, 'bold')).pack(side='left', padx=5)
        tk.Button(search_frame, text="Show All", command=self.load_data,
                 bg='#34495e', fg='white', font=('Arial', 10, 'bold')).pack(side='left', padx=5)
        
        # Table Frame
        table_frame = tk.LabelFrame(self.parent, text="Registered Animals", 
                                   font=('Arial', 12, 'bold'), bg='#ecf0f1')
        table_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Treeview
        columns = ('ID', 'Nickname', 'Tag ID', 'Sex', 'Age', 'Species', 'Zone', 'Reg Date')
        self.tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=8)
        
        widths = [60, 100, 100, 80, 60, 120, 120, 100]
        for col, width in zip(columns, widths):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=width)
        
        scrollbar = ttk.Scrollbar(table_frame, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        self.tree.bind('<ButtonRelease-1>', self.on_select)
        
        self.load_data()
    
    def load_species(self):
        query = "SELECT Species_ID, Name FROM Species"
        results = self.db.fetch_all(query)
        self.species_dict = {f"{row[0]} - {row[1]}": row[0] for row in results}
        self.species['values'] = list(self.species_dict.keys())
    
    def load_zones(self):
        query = "SELECT Zone_ID, Name FROM Zone"
        results = self.db.fetch_all(query)
        self.zone_dict = {f"{row[0]} - {row[1]}": row[0] for row in results}
        self.zone['values'] = list(self.zone_dict.keys())
    
    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        query = """SELECT a.Animal_ID, a.Nickname, a.Tag_ID, a.Sex, a.Age, 
                   s.Name, z.Name, a.Registration_Date
                   FROM Animal a
                   LEFT JOIN Species s ON a.Species_ID = s.Species_ID
                   LEFT JOIN Zone z ON a.Zone_ID = z.Zone_ID"""
        results = self.db.fetch_all(query)
        
        for row in results:
            self.tree.insert('', 'end', values=row)
    
    def add_animal(self):
        if not self.tag_id.get() or not self.species.get():
            messagebox.showwarning("Input Error", "Tag ID and Species are required!")
            return
        
        # Check if Tag ID is unique
        check_query = "SELECT COUNT(*) FROM Animal WHERE Tag_ID=%s"
        if self.db.fetch_one(check_query, (self.tag_id.get(),))[0] > 0:
            messagebox.showerror("Error", "Tag ID must be unique!")
            return
        
        query = """INSERT INTO Animal (Nickname, Sex, Age, Tag_ID, Species_ID, Zone_ID) 
                   VALUES (%s, %s, %s, %s, %s, %s)"""
        params = (self.nickname.get() or None, self.sex.get(), self.age.get() or None,
                 self.tag_id.get(), self.species_dict.get(self.species.get()),
                 self.zone_dict.get(self.zone.get()) if self.zone.get() else None)
        
        if self.db.execute_query(query, params):
            messagebox.showinfo("Success", "Animal registered successfully!")
            self.clear_form()
            self.load_data()
        else:
            messagebox.showerror("Error", "Failed to register animal!")
    
    def update_animal(self):
        if not self.animal_id.get():
            messagebox.showwarning("Input Error", "Please select an animal to update!")
            return
        
        query = """UPDATE Animal SET Nickname=%s, Sex=%s, Age=%s, Tag_ID=%s, 
                   Species_ID=%s, Zone_ID=%s WHERE Animal_ID=%s"""
        params = (self.nickname.get() or None, self.sex.get(), self.age.get() or None,
                 self.tag_id.get(), self.species_dict.get(self.species.get()),
                 self.zone_dict.get(self.zone.get()) if self.zone.get() else None,
                 self.animal_id.get())
        
        if self.db.execute_query(query, params):
            messagebox.showinfo("Success", "Animal updated successfully!")
            self.clear_form()
            self.load_data()
        else:
            messagebox.showerror("Error", "Failed to update animal!")
    
    def delete_animal(self):
        if not self.animal_id.get():
            messagebox.showwarning("Input Error", "Please select an animal to delete!")
            return
        
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this animal?"):
            query = "DELETE FROM Animal WHERE Animal_ID=%s"
            if self.db.execute_query(query, (self.animal_id.get(),)):
                messagebox.showinfo("Success", "Animal deleted successfully!")
                self.clear_form()
                self.load_data()
            else:
                messagebox.showerror("Error", "Failed to delete animal!")
    
    def search_animal(self):
        search_term = self.search_entry.get()
        if not search_term:
            self.load_data()
            return
        
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        query = """SELECT a.Animal_ID, a.Nickname, a.Tag_ID, a.Sex, a.Age, 
                   s.Name, z.Name, a.Registration_Date
                   FROM Animal a
                   LEFT JOIN Species s ON a.Species_ID = s.Species_ID
                   LEFT JOIN Zone z ON a.Zone_ID = z.Zone_ID
                   WHERE a.Tag_ID LIKE %s"""
        results = self.db.fetch_all(query, (f'%{search_term}%',))
        
        for row in results:
            self.tree.insert('', 'end', values=row)
    
    def on_select(self, event):
        selected = self.tree.selection()
        if selected:
            values = self.tree.item(selected[0])['values']
            self.animal_id.config(state='normal')
            self.animal_id.delete(0, 'end')
            self.animal_id.insert(0, values[0])
            self.animal_id.config(state='readonly')
            self.nickname.delete(0, 'end')
            self.nickname.insert(0, values[1] if values[1] else '')
            self.tag_id.delete(0, 'end')
            self.tag_id.insert(0, values[2])
            self.sex.set(values[3])
            self.age.delete(0, 'end')
            self.age.insert(0, values[4] if values[4] else '')
            
            # Set species and zone
            for key, val in self.species_dict.items():
                if values[5] in key:
                    self.species.set(key)
                    break
            for key, val in self.zone_dict.items():
                if values[6] and values[6] in key:
                    self.zone.set(key)
                    break
    
    def clear_form(self):
        self.animal_id.config(state='normal')
        self.animal_id.delete(0, 'end')
        self.animal_id.config(state='readonly')
        self.nickname.delete(0, 'end')
        self.tag_id.delete(0, 'end')
        self.sex.set('Male')
        self.age.delete(0, 'end')
        self.species.set('')
        self.zone.set('')
