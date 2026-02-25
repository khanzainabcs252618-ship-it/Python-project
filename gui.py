import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from database import DatabaseManager
from calculator import BudgetCalculator

class BudgetManagerGUI:
    
    def __init__(self, root):
        self.root = root
        self.root.title("Budget Manager")
        self.root.geometry("900x600")
        self.db = DatabaseManager()
        
        # Configure style
        self.root.configure(bg='#f0f0f0')
        
        self.setup_ui()
        self.refresh_display()
    
    def setup_ui(self):
        """Setup the main user interface"""
        # Title
        title_label = tk.Label(
            self.root, 
            text="Budget Manager", 
            font=("Arial", 20, "bold"),
            bg='#f0f0f0'
        )
        title_label.pack(pady=10)
        
        # Create notebook (tabs)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Tab 1: Add Transaction
        self.add_transaction_tab()
        
        # Tab 2: View Transactions
        self.view_transactions_tab()
        
        # Tab 3: Budget Status
        self.budget_status_tab()
        
        # Tab 4: Set Budget Limits
        self.set_budget_tab()
    
    def add_transaction_tab(self):
        """Tab for adding new transactions"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Add Transaction")
        
        # Date
        ttk.Label(frame, text="Date (YYYY-MM-DD):").grid(row=0, column=0, sticky="w", padx=10, pady=5)
        self.date_entry = ttk.Entry(frame)
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.date_entry.grid(row=0, column=1, sticky="ew", padx=10, pady=5)
        
        # Category
        ttk.Label(frame, text="Category:").grid(row=1, column=0, sticky="w", padx=10, pady=5)
        self.category_entry = ttk.Entry(frame)
        self.category_entry.grid(row=1, column=1, sticky="ew", padx=10, pady=5)
        
        # Amount
        ttk.Label(frame, text="Amount:").grid(row=2, column=0, sticky="w", padx=10, pady=5)
        self.amount_entry = ttk.Entry(frame)
        self.amount_entry.grid(row=2, column=1, sticky="ew", padx=10, pady=5)
        
        # Description
        ttk.Label(frame, text="Description:").grid(row=3, column=0, sticky="w", padx=10, pady=5)
        self.description_entry = ttk.Entry(frame)
        self.description_entry.grid(row=3, column=1, sticky="ew", padx=10, pady=5)
        
        # Transaction Type
        ttk.Label(frame, text="Type:").grid(row=4, column=0, sticky="w", padx=10, pady=5)
        self.type_var = tk.StringVar(value="Expense")
        type_frame = ttk.Frame(frame)
        type_frame.grid(row=4, column=1, sticky="w", padx=10, pady=5)
        ttk.Radiobutton(type_frame, text="Expense", variable=self.type_var, value="Expense").pack(side=tk.LEFT)
        ttk.Radiobutton(type_frame, text="Income", variable=self.type_var, value="Income").pack(side=tk.LEFT)
        
        # Add Button
        ttk.Button(frame, text="Add Transaction", command=self.add_transaction).grid(
            row=5, column=0, columnspan=2, pady=20
        )
        
        frame.columnconfigure(1, weight=1)
    
    def add_transaction(self):
        """Add a new transaction"""
        try:
            date = self.date_entry.get()
            category = self.category_entry.get()
            amount = float(self.amount_entry.get())
            description = self.description_entry.get()
            transaction_type = self.type_var.get()
            
            if not category:
                messagebox.showerror("Error", "Please enter a category")
                return
            
            self.db.add_transaction(date, category, amount, description, transaction_type)
            messagebox.showinfo("Success", "Transaction added successfully!")
            
            # Clear entries
            self.date_entry.delete(0, tk.END)
            self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
            self.category_entry.delete(0, tk.END)
            self.amount_entry.delete(0, tk.END)
            self.description_entry.delete(0, tk.END)
            
            self.refresh_display()
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid amount")
    
    def view_transactions_tab(self):
        """Tab for viewing all transactions"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="View Transactions")
        
        # Create Treeview
        columns = ("ID", "Date", "Category", "Amount", "Description", "Type")
        self.tree = ttk.Treeview(frame, columns=columns, height=15)
        self.tree.column("#0", width=0, stretch=tk.NO)
        
        for col in columns:
            self.tree.column(col, anchor=tk.W, width=130)
            self.tree.heading(col, text=col, anchor=tk.W)
        
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Delete Button
        ttk.Button(frame, text="Delete Selected", command=self.delete_transaction).pack(pady=5)
    
    def delete_transaction(self):
        """Delete selected transaction"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a transaction to delete")
            return
        
        item = self.tree.item(selected[0])
        transaction_id = item['values'][0]
        
        self.db.delete_transaction(transaction_id)
        messagebox.showinfo("Success", "Transaction deleted!")
        self.refresh_display()
    
    def budget_status_tab(self):
        """Tab for displaying budget status and balance"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Budget Status")
        
        self.status_text = tk.Text(frame, height=20, width=80)
        self.status_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    def set_budget_tab(self):
        """Tab for setting budget limits"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Set Budget Limits")
        
        ttk.Label(frame, text="Category:").grid(row=0, column=0, sticky="w", padx=10, pady=5)
        self.budget_category_entry = ttk.Entry(frame)
        self.budget_category_entry.grid(row=0, column=1, sticky="ew", padx=10, pady=5)
        
        ttk.Label(frame, text="Limit Amount:").grid(row=1, column=0, sticky="w", padx=10, pady=5)
        self.budget_limit_entry = ttk.Entry(frame)
        self.budget_limit_entry.grid(row=1, column=1, sticky="ew", padx=10, pady=5)
        
        ttk.Button(frame, text="Set Limit", command=self.set_budget_limit).grid(
            row=2, column=0, columnspan=2, pady=20
        )
        
        frame.columnconfigure(1, weight=1)
    
    def set_budget_limit(self):
        """Set budget limit for a category"""
        try:
            category = self.budget_category_entry.get()
            limit = float(self.budget_limit_entry.get())
            
            if not category:
                messagebox.showerror("Error", "Please enter a category")
                return
            
            self.db.set_budget_limit(category, limit)
            messagebox.showinfo("Success", "Budget limit set successfully!")
            
            self.budget_category_entry.delete(0, tk.END)
            self.budget_limit_entry.delete(0, tk.END)
            
            self.refresh_display()
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid amount")
    
    def refresh_display(self):
        """Refresh all displays with latest data"""
        # Update transactions view
        transactions = self.db.get_all_transactions()
        self.tree.delete(*self.tree.get_children())
        for transaction in transactions:
            self.tree.insert("", tk.END, values=transaction)
        
        # Update budget status
        calculator = BudgetCalculator(transactions)
        budget_limits = self.db.get_budget_limits()
        
        status_text = "=" * 60 + "\n"
        status_text += "FINANCIAL SUMMARY\n"
        status_text += "=" * 60 + "\n\n"
        
        status_text += f"Total Income: Rs. {calculator.calculate_total_income()}\n"
        status_text += f"Total Expenses: Rs. {calculator.calculate_total_expense()}\n"
        status_text += f"Current Balance: Rs. {calculator.calculate_balance()}\n\n"
        
        status_text += "=" * 60 + "\n"
        status_text += "CATEGORY SPENDING\n"
        status_text += "=" * 60 + "\n"
        
        category_spending = calculator.get_category_spending()
        for category, amount in category_spending.items():
            status_text += f"{category}: Rs. {amount}\n"
        
        if budget_limits:
            status_text += "\n" + "=" * 60 + "\n"
            status_text += "BUDGET LIMITS STATUS\n"
            status_text += "=" * 60 + "\n"
            
            budget_status = calculator.check_budget_status(budget_limits)
            for category, status in budget_status.items():
                status_text += f"\n{category}:\n"
                status_text += f"  Spent: Rs. {status['spent']} / Rs. {status['limit']}\n"
                status_text += f"  Usage: {status['percentage']}%\n"
                if status['over_budget']:
                    status_text += f"  ⚠ OVER BUDGET!\n"
        
        self.status_text.delete(1.0, tk.END)
        self.status_text.insert(1.0, status_text)
