import tkinter as tk
from tkinter import ttk, messagebox

class SpeciesModule:
    def __init__(self, parent, db):
        self.parent = parent
        self.db = db
        self.create_ui()
    
    def create_ui(self):
        # Title
        title = tk.Label(self.parent, text="🦁 Species Management", 
                        font=('Arial', 20, 'bold'), bg='#ecf0f1')
        title.pack(pady=20)
        
        # Form Frame
        form_frame = tk.LabelFrame(self.parent, text="Add/Update Species", 
                                  font=('Arial', 12, 'bold'), bg='#ecf0f1')
        form_frame.pack(fill='x', padx=20, pady=10)
        
        # Form fields
        tk.Label(form_frame, text="Species ID:", bg='#ecf0f1').grid(row=0, column=0, padx=10, pady=5, sticky='e')
        self.species_id = tk.Entry(form_frame, width=30)
        self.species_id.grid(row=0, column=1, padx=10, pady=5)
        
        tk.Label(form_frame, text="Name:", bg='#ecf0f1').grid(row=0, column=2, padx=10, pady=5, sticky='e')
        self.name = tk.Entry(form_frame, width=30)
        self.name.grid(row=0, column=3, padx=10, pady=5)
        
        tk.Label(form_frame, text="Category:", bg='#ecf0f1').grid(row=1, column=0, padx=10, pady=5, sticky='e')
        self.category = ttk.Combobox(form_frame, width=28, state='readonly',
                                    values=['Endangered', 'Vulnerable', 'Near Threatened', 
                                           'Least Concern', 'Critically Endangered'])
        self.category.grid(row=1, column=1, padx=10, pady=5)
        
        tk.Label(form_frame, text="Diet:", bg='#ecf0f1').grid(row=1, column=2, padx=10, pady=5, sticky='e')
        self.diet = tk.Entry(form_frame, width=30)
        self.diet.grid(row=1, column=3, padx=10, pady=5)
        
        tk.Label(form_frame, text="Avg Lifespan (years):", bg='#ecf0f1').grid(row=2, column=0, padx=10, pady=5, sticky='e')
        self.lifespan = tk.Entry(form_frame, width=30)
        self.lifespan.grid(row=2, column=1, padx=10, pady=5)
        
        tk.Label(form_frame, text="Habitat:", bg='#ecf0f1').grid(row=2, column=2, padx=10, pady=5, sticky='e')
        self.habitat = tk.Entry(form_frame, width=30)
        self.habitat.grid(row=2, column=3, padx=10, pady=5)
        
        # Buttons
        btn_frame = tk.Frame(form_frame, bg='#ecf0f1')
        btn_frame.grid(row=3, column=0, columnspan=4, pady=10)
        
        tk.Button(btn_frame, text="Add Species", command=self.add_species,
                 bg='#27ae60', fg='white', font=('Arial', 10, 'bold'), width=15).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Update Species", command=self.update_species,
                 bg='#3498db', fg='white', font=('Arial', 10, 'bold'), width=15).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Delete Species", command=self.delete_species,
                 bg='#e74c3c', fg='white', font=('Arial', 10, 'bold'), width=15).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Clear Form", command=self.clear_form,
                 bg='#95a5a6', fg='white', font=('Arial', 10, 'bold'), width=15).pack(side='left', padx=5)
        
        # Table Frame
        table_frame = tk.LabelFrame(self.parent, text="Species List", 
                                   font=('Arial', 12, 'bold'), bg='#ecf0f1')
        table_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Treeview
        columns = ('ID', 'Name', 'Category', 'Diet', 'Lifespan', 'Habitat')
        self.tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=10)
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)
        
        scrollbar = ttk.Scrollbar(table_frame, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        self.tree.bind('<ButtonRelease-1>', self.on_select)
        
        self.load_data()
    
    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        query = "SELECT * FROM Species"
        results = self.db.fetch_all(query)
        
        for row in results:
            self.tree.insert('', 'end', values=row)
    
    def add_species(self):
        if not self.species_id.get() or not self.name.get() or not self.category.get():
            messagebox.showwarning("Input Error", "Please fill required fields!")
            return
        
        query = """INSERT INTO Species (Species_ID, Name, Category, Diet, Avg_Lifespan, Habitat) 
                   VALUES (%s, %s, %s, %s, %s, %s)"""
        params = (self.species_id.get(), self.name.get(), self.category.get(),
                 self.diet.get(), self.lifespan.get() or None, self.habitat.get())
        
        if self.db.execute_query(query, params):
            messagebox.showinfo("Success", "Species added successfully!")
            self.clear_form()
            self.load_data()
        else:
            messagebox.showerror("Error", "Failed to add species!")
    
    def update_species(self):
        if not self.species_id.get():
            messagebox.showwarning("Input Error", "Please select a species to update!")
            return
        
        query = """UPDATE Species SET Name=%s, Category=%s, Diet=%s, 
                   Avg_Lifespan=%s, Habitat=%s WHERE Species_ID=%s"""
        params = (self.name.get(), self.category.get(), self.diet.get(),
                 self.lifespan.get() or None, self.habitat.get(), self.species_id.get())
        
        if self.db.execute_query(query, params):
            messagebox.showinfo("Success", "Species updated successfully!")
            self.clear_form()
            self.load_data()
        else:
            messagebox.showerror("Error", "Failed to update species!")
    
    def delete_species(self):
        if not self.species_id.get():
            messagebox.showwarning("Input Error", "Please select a species to delete!")
            return
        
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this species?"):
            query = "DELETE FROM Species WHERE Species_ID=%s"
            if self.db.execute_query(query, (self.species_id.get(),)):
                messagebox.showinfo("Success", "Species deleted successfully!")
                self.clear_form()
                self.load_data()
            else:
                messagebox.showerror("Error", "Failed to delete species!")
    
    def on_select(self, event):
        selected = self.tree.selection()
        if selected:
            values = self.tree.item(selected[0])['values']
            self.species_id.delete(0, 'end')
            self.species_id.insert(0, values[0])
            self.name.delete(0, 'end')
            self.name.insert(0, values[1])
            self.category.set(values[2])
            self.diet.delete(0, 'end')
            self.diet.insert(0, values[3] if values[3] else '')
            self.lifespan.delete(0, 'end')
            self.lifespan.insert(0, values[4] if values[4] else '')
            self.habitat.delete(0, 'end')
            self.habitat.insert(0, values[5] if values[5] else '')
    
    def clear_form(self):
        self.species_id.delete(0, 'end')
        self.name.delete(0, 'end')
        self.category.set('')
        self.diet.delete(0, 'end')
        self.lifespan.delete(0, 'end')
        self.habitat.delete(0, 'end')
