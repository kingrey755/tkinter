import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

class ExpenseTracker(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Expense Tracker")
        
        self.expenses = []
        
        self.create_widgets()
        
    def create_widgets(self):
        entry_frame = ttk.LabelFrame(self, text="Add Expense")
        entry_frame.pack(padx=10, pady=10, fill="x")
        
        ttk.Label(entry_frame, text="Description:").grid(row=0, column=0, sticky="w")
        self.description_entry = ttk.Entry(entry_frame, width=30)
        self.description_entry.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(entry_frame, text="Amount:").grid(row=1, column=0, sticky="w")
        self.amount_entry = ttk.Entry(entry_frame, width=15)
        self.amount_entry.grid(row=1, column=1, padx=5, pady=5)
        
        add_button = ttk.Button(entry_frame, text="Add Expense", command=self.add_expense)
        add_button.grid(row=2, column=0, columnspan=2, pady=5)
        
        list_frame = ttk.LabelFrame(self, text="Expense List")
        list_frame.pack(padx=10, pady=10, fill="both", expand=True)
        
        self.tree = ttk.Treeview(list_frame, columns=("Description", "Amount"), show="headings")
        self.tree.column("Description", width=200)
        self.tree.heading("Description", text="Description")
        self.tree.heading("Amount", text="Amount")
        self.tree.pack(fill="both", expand=True)
 
        total_frame = ttk.LabelFrame(self, text="Total Expense")
        total_frame.pack(padx=10, pady=5, fill="x")
        
        self.total_label = ttk.Label(total_frame, text="Total: £0.00")
        self.total_label.pack()
        
    def add_expense(self):
        description = self.description_entry.get()
        amount = self.amount_entry.get()
        if description and amount:
            self.expenses.append((description, float(amount)))
            self.update_expense_list()
            self.update_total()
            self.clear_entries()
        else:
            tk.messagebox.showwarning("Warning", "Please enter both description and amount.")
    
    def update_expense_list(self):
        self.tree.delete(*self.tree.get_children())
        for expense in self.expenses:
            self.tree.insert("", tk.END, values=expense)
    
    def update_total(self):
        total = sum(amount for _, amount in self.expenses)
        self.total_label.config(text=f"Total: £{total:.2f}")
    
    def clear_entries(self):
        self.description_entry.delete(0, tk.END)
        self.amount_entry.delete(0, tk.END)

if __name__ == "__main__":
    app = ExpenseTracker()
    app.mainloop()
