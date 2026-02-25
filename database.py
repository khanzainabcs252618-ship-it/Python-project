import sqlite3
from datetime import datetime

class DatabaseManager:
    
    def __init__(self, db_name="budget.db"):
        self.db_name = db_name
        self.create_tables()
    
    def create_tables(self):
        """Create necessary tables if they don't exist"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        # Create transactions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                category TEXT NOT NULL,
                amount REAL NOT NULL,
                description TEXT,
                transaction_type TEXT NOT NULL
            )
        ''')
        
        # Create budget table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS budget (
                category TEXT PRIMARY KEY,
                limit_amount REAL NOT NULL
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_transaction(self, date, category, amount, description, transaction_type):
        """Add a new transaction (income/expense)"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO transactions (date, category, amount, description, transaction_type)
            VALUES (?, ?, ?, ?, ?)
        ''', (date, category, amount, description, transaction_type))
        
        conn.commit()
        conn.close()
    
    def get_all_transactions(self):
        """Retrieve all transactions from database"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM transactions ORDER BY date DESC')
        transactions = cursor.fetchall()
        
        conn.close()
        return transactions
    
    def get_transactions_by_type(self, transaction_type):
        """Get transactions by type (income or expense)"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute(
            'SELECT * FROM transactions WHERE transaction_type = ? ORDER BY date DESC',
            (transaction_type,)
        )
        transactions = cursor.fetchall()
        
        conn.close()
        return transactions
    
    def set_budget_limit(self, category, limit_amount):
        """Set or update budget limit for a category"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT OR REPLACE INTO budget (category, limit_amount)
            VALUES (?, ?)
        ''', (category, limit_amount))
        
        conn.commit()
        conn.close()
    
    def get_budget_limits(self):
        """Retrieve all budget limits"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM budget')
        limits = cursor.fetchall()
        
        conn.close()
        return limits
    
    def delete_transaction(self, transaction_id):
        """Delete a transaction by ID"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM transactions WHERE id = ?', (transaction_id,))
        
        conn.commit()
        conn.close()
