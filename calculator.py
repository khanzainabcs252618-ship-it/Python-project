class BudgetCalculator:
    
    def __init__(self, transactions):
        self.transactions = transactions
    
    def calculate_total_income(self):
        """Calculate total income"""
        total = 0
        for transaction in self.transactions:
            if transaction[5] == 'Income':  # transaction_type is at index 5
                total += transaction[3]  # amount is at index 3
        return round(total, 2)
    
    def calculate_total_expense(self):
        """Calculate total expenses"""
        total = 0
        for transaction in self.transactions:
            if transaction[5] == 'Expense':
                total += transaction[3]
        return round(total, 2)
    
    def calculate_balance(self):
        """Calculate current balance (income - expense)"""
        income = self.calculate_total_income()
        expense = self.calculate_total_expense()
        return round(income - expense, 2)
    
    def get_category_spending(self):
        """Get total spending by category"""
        category_data = {}
        for transaction in self.transactions:
            if transaction[5] == 'Expense':  # Only count expenses
                category = transaction[2]  # category is at index 2
                amount = transaction[3]
                
                if category not in category_data:
                    category_data[category] = 0
                category_data[category] += amount
        
        return {k: round(v, 2) for k, v in category_data.items()}
    
    def check_budget_status(self, category_limits):
        """Check if expenses exceed budget limits"""
        category_spending = self.get_category_spending()
        status = {}
        
        for category, limit in category_limits:
            spent = category_spending.get(category, 0)
            percentage = (spent / limit * 100) if limit > 0 else 0
            status[category] = {
                'spent': round(spent, 2),
                'limit': limit,
                'percentage': round(percentage, 1),
                'over_budget': spent > limit
            }
        
        return status
