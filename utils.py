from datetime import datetime

class Validator:
    
    @staticmethod
    def validate_date(date_string):
        """Validate if date is in correct format (YYYY-MM-DD)"""
        try:
            datetime.strptime(date_string, "%Y-%m-%d")
            return True
        except ValueError:
            return False
    
    @staticmethod
    def validate_amount(amount_string):
        """Validate if amount is a positive number"""
        try:
            amount = float(amount_string)
            return amount > 0
        except ValueError:
            return False
    
    @staticmethod
    def validate_category(category):
        """Validate if category is not empty"""
        return len(category.strip()) > 0

class Formatter:
    """
    Provides formatting functions for display purposes.
    Formats currency, dates, and other data for user-friendly display.
    """
    
    @staticmethod
    def format_currency(amount):
        """Format amount as currency"""
        return f"Rs. {amount:,.2f}"
    
    @staticmethod
    def format_date(date_string):
        """Format date for display"""
        try:
            date_obj = datetime.strptime(date_string, "%Y-%m-%d")
            return date_obj.strftime("%d-%m-%Y")
        except ValueError:
            return date_string
    
    @staticmethod
    def format_percentage(value, decimals=1):
        """Format percentage value"""
        return f"{value:.{decimals}f}%"
