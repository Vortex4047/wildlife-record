import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

class HealthModule:
    def __init__(self, parent, db):
        self.parent = parent
        self.db = db
        self.create_ui()
    
    def create_ui(self):
        # Title
        title = tk.Label(self.parent, text="🏥 Animal Health Reports", 
                        font=('Arial', 20, 'bold'), bg='#ecf0f1')
        title.pack(pady=20)
        
        # Form Frame
        form_frame = tk.LabelFrame(self.parent, text="Add/Update Health Check", 
                                  font=('Arial', 12, 'bold'), bg='#ecf0f1')
        form_frame.pack(fill='x', padx=20, pady=10)
        
        # Form fields
        tk.Label(form_frame, text="Check ID:", bg='#ecf0f1').grid(row=0, column=0, padx=10, pady=5, sticky='e')
        self.check_id = tk.Entry(form_frame, width=30)
        self.check_id.grid(row=0, column=1, padx=10, pady=5)
        
        tk.Label(form_frame, text="Animal:", bg='#ecf0f1').grid(row=0, column=2, padx=10, pady=5, sticky='e')
        self.animal = ttk.Combobox(form_frame, width=28, state='readonly')
        self.animal.grid(row=0, column=3, padx=10, pady=5)
        self.load_animals()
        
        tk.Label(form_frame, text="Ranger:", bg='#ecf0f1').grid(row=1, column=0, padx=10, pady=5, sticky='e')
        self.ranger = ttk.Combobox(form_frame, width=28, state='readonly')
        self.ranger.grid(row=1, column=1, padx=10, pady=5)
        self.load_rangers()
        
        tk.Label(form_frame, text="Check Date:", bg='#ecf0f1').grid(row=1, column=2, padx=10, pady=5, sticky='e')
        self.check_date = tk.Entry(form_frame, width=30)
        self.check_date.insert(0, datetime.now().strftime('%Y-%m-%d'))
        self.check_date.grid(row=1, column=3, padx=10, pady=5)
        
        tk.Label(form_frame, text="Weight (kg):", bg='#ecf0f1').grid(row=2, column=0, padx=10, pady=5, sticky='e')
        self.weight = tk.Entry(form_frame, width=30)
        self.weight.grid(row=2, column=1, padx=10, pady=5)
        
        tk.Label(form_frame, text="Condition:", bg='#ecf0f1').grid(row=2, column=2, padx=10, pady=5, sticky='e')
        self.condition = ttk.Combobox(form_frame, width=28, state='readonly',
                                     values=['Excellent', 'Good', 'Fair', 'Poor', 'Critical'])
        self.condition.grid(row=2, column=3, padx=10, pady=5)
        
        tk.Label(form_frame, text="Notes:", bg='#ecf0f1').grid(row=3, column=0, padx=10, pady=5, sticky='ne')
        self.notes = tk.Text(form_frame, width=30, height=3)
        self.notes.grid(row=3, column=1, columnspan=3, padx=10, pady=5, sticky='ew')
        
        # Buttons
        btn_frame = tk.Frame(form_frame, bg='#ecf0f1')
        btn_frame.grid(row=4, column=0, columnspan=4, pady=10)
        
        tk.Button(btn_frame, text="Add Health Check", command=self.add_health_check,
                 bg='#27ae60', fg='white', font=('Arial', 10, 'bold'), width=15).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Update Check", command=self.update_health_check,
                 bg='#3498db', fg='white', font=('Arial', 10, 'bold'), width=15).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Delete Check", command=self.delete_health_check,
                 bg='#e74c3c', fg='white', font=('Arial', 10, 'bold'), width=15).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Clear Form", command=self.clear_form,
                 bg='#95a5a6', fg='white', font=('Arial', 10, 'bold'), width=15).pack(side='left', padx=5)
        
        # Filter Frame
        filter_frame = tk.Frame(self.parent, bg='#ecf0f1')
        filter_frame.pack(fill='x', padx=20, pady=5)
        
        tk.Label(filter_frame, text="Filter by Condition:", bg='#ecf0f1', font=('Arial', 10)).pack(side='left', padx=5)
        self.filter_condition = ttk.Combobox(filter_frame, width=20, state='readonly',
                                            values=['All', 'Critical', 'Poor', 'Fair', 'Good', 'Excellent'])
        self.filter_condition.set('All')
        self.filter_condition.pack(side='left', padx=5)
        tk.Button(filter_frame, text="Apply Filter", command=self.apply_filter,
                 bg='#9b59b6', fg='white', font=('Arial', 10, 'bold')).pack(side='left', padx=5)
        
        # Table Frame
        table_frame = tk.LabelFrame(self.parent, text="Health Check Records", 
                                   font=('Arial', 12, 'bold'), bg='#ecf0f1')
        table_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Treeview
        columns = ('Check ID', 'Animal', 'Ranger', 'Date', 'Weight', 'Condition', 'Notes')
        self.tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=8)
        
        widths = [80, 120, 120, 100, 80, 100, 200]
        for col, width in zip(columns, widths):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=width)
        
        scrollbar = ttk.Scrollbar(table_frame, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        self.tree.bind('<ButtonRelease-1>', self.on_select)
        
        self.load_data()
    
    def load_animals(self):
        query = "SELECT Animal_ID, Nickname, Tag_ID FROM Animal"
        results = self.db.fetch_all(query)
        self.animal_dict = {f"{row[0]} - {row[1] or row[2]}": row[0] for row in results}
        self.animal['values'] = list(self.animal_dict.keys())
    
    def load_rangers(self):
        query = "SELECT Ranger_ID, Name FROM Ranger"
        results = self.db.fetch_all(query)
        self.ranger_dict = {f"{row[0]} - {row[1]}": row[0] for row in results}
        self.ranger['values'] = list(self.ranger_dict.keys())
    
    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        query = """SELECT h.Check_ID, COALESCE(a.Nickname, a.Tag_ID), r.Name, 
                   h.CheckDate, h.Weight, h.`Condition`, h.Notes
                   FROM HealthCheck h
                   LEFT JOIN Animal a ON h.Animal_ID = a.Animal_ID
                   LEFT JOIN Ranger r ON h.Ranger_ID = r.Ranger_ID
                   ORDER BY h.CheckDate DESC"""
        results = self.db.fetch_all(query)
        
        for row in results:
            # Highlight critical conditions
            if row[5] == 'Critical':
                item_id = self.tree.insert('', 'end', values=row, tags=('critical',))
            else:
                self.tree.insert('', 'end', values=row)
        
        self.tree.tag_configure('critical', background='#ffcccc')
    
    def apply_filter(self):
        condition = self.filter_condition.get()
        
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        if condition == 'All':
            self.load_data()
            return
        
        query = """SELECT h.Check_ID, COALESCE(a.Nickname, a.Tag_ID), r.Name, 
                   h.CheckDate, h.Weight, h.`Condition`, h.Notes
                   FROM HealthCheck h
                   LEFT JOIN Animal a ON h.Animal_ID = a.Animal_ID
                   LEFT JOIN Ranger r ON h.Ranger_ID = r.Ranger_ID
                   WHERE h.`Condition` = %s
                   ORDER BY h.CheckDate DESC"""
        results = self.db.fetch_all(query, (condition,))
        
        for row in results:
            if row[5] == 'Critical':
                self.tree.insert('', 'end', values=row, tags=('critical',))
            else:
                self.tree.insert('', 'end', values=row)
        
        self.tree.tag_configure('critical', background='#ffcccc')
    
    def add_health_check(self):
        if not self.check_id.get() or not self.animal.get() or not self.condition.get():
            messagebox.showwarning("Input Error", "Check ID, Animal, and Condition are required!")
            return
        
        query = """INSERT INTO HealthCheck (Check_ID, Animal_ID, Ranger_ID, CheckDate, Weight, `Condition`, Notes) 
                   VALUES (%s, %s, %s, %s, %s, %s, %s)"""
        params = (self.check_id.get(), self.animal_dict.get(self.animal.get()),
                 self.ranger_dict.get(self.ranger.get()) if self.ranger.get() else None,
                 self.check_date.get(), self.weight.get() or None,
                 self.condition.get(), self.notes.get('1.0', 'end-1c'))
        
        if self.db.execute_query(query, params):
            # Alert if condition is Critical
            if self.condition.get() == 'Critical':
                messagebox.showwarning("⚠️ CRITICAL ALERT", 
                                      "Animal condition is CRITICAL! Urgent follow-up required!")
            else:
                messagebox.showinfo("Success", "Health check added successfully!")
            self.clear_form()
            self.load_data()
        else:
            messagebox.showerror("Error", "Failed to add health check!")
    
    def update_health_check(self):
        if not self.check_id.get():
            messagebox.showwarning("Input Error", "Please select a health check to update!")
            return
        
        query = """UPDATE HealthCheck SET Animal_ID=%s, Ranger_ID=%s, CheckDate=%s, 
                   Weight=%s, `Condition`=%s, Notes=%s WHERE Check_ID=%s"""
        params = (self.animal_dict.get(self.animal.get()),
                 self.ranger_dict.get(self.ranger.get()) if self.ranger.get() else None,
                 self.check_date.get(), self.weight.get() or None,
                 self.condition.get(), self.notes.get('1.0', 'end-1c'),
                 self.check_id.get())
        
        if self.db.execute_query(query, params):
            if self.condition.get() == 'Critical':
                messagebox.showwarning("⚠️ CRITICAL ALERT", 
                                      "Animal condition is CRITICAL! Urgent follow-up required!")
            else:
                messagebox.showinfo("Success", "Health check updated successfully!")
            self.clear_form()
            self.load_data()
        else:
            messagebox.showerror("Error", "Failed to update health check!")
    
    def delete_health_check(self):
        if not self.check_id.get():
            messagebox.showwarning("Input Error", "Please select a health check to delete!")
            return
        
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this health check?"):
            query = "DELETE FROM HealthCheck WHERE Check_ID=%s"
            if self.db.execute_query(query, (self.check_id.get(),)):
                messagebox.showinfo("Success", "Health check deleted successfully!")
                self.clear_form()
                self.load_data()
            else:
                messagebox.showerror("Error", "Failed to delete health check!")
    
    def on_select(self, event):
        selected = self.tree.selection()
        if selected:
            values = self.tree.item(selected[0])['values']
            self.check_id.delete(0, 'end')
            self.check_id.insert(0, values[0])
            
            # Set animal and ranger
            for key, val in self.animal_dict.items():
                if values[1] in key:
                    self.animal.set(key)
                    break
            for key, val in self.ranger_dict.items():
                if values[2] and values[2] in key:
                    self.ranger.set(key)
                    break
            
            self.check_date.delete(0, 'end')
            self.check_date.insert(0, values[3])
            self.weight.delete(0, 'end')
            self.weight.insert(0, values[4] if values[4] else '')
            self.condition.set(values[5])
            self.notes.delete('1.0', 'end')
            self.notes.insert('1.0', values[6] if values[6] else '')
    
    def clear_form(self):
        self.check_id.delete(0, 'end')
        self.animal.set('')
        self.ranger.set('')
        self.check_date.delete(0, 'end')
        self.check_date.insert(0, datetime.now().strftime('%Y-%m-%d'))
        self.weight.delete(0, 'end')
        self.condition.set('')
        self.notes.delete('1.0', 'end')
