import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_test_data(num_records=100):
    """Generate test expense data"""
    
    # Categories and descriptions
    categories = {
        'Food & Dining': ['Restaurant', 'Coffee shop', 'Grocery shopping', 'Fast food', 'Food delivery'],
        'Transportation': ['Uber ride', 'Gasoline', 'Taxi fare', 'Train tickets', 'Flight tickets', 'Bus fare'],
        'Shopping': ['Online shopping', 'Clothing', 'Electronics', 'Books', 'Home decor'],
        'Entertainment': ['Movie tickets', 'Concert tickets', 'Netflix subscription', 'Gaming', 'Sports events'],
        'Bills & Utilities': ['Electricity bill', 'Internet bill', 'Phone bill', 'Water bill', 'Gas bill'],
        'Healthcare': ['Pharmacy', 'Doctor visit', 'Medicines', 'Health insurance', 'Gym membership'],
        'Education': ['Books', 'Online course', 'Tuition fees', 'Workshop', 'Training materials'],
        'Travel': ['Hotel booking', 'Flight tickets', 'Local transport', 'Travel insurance', 'Sightseeing'],
        'Personal Care': ['Haircut', 'Spa treatment', 'Skincare', 'Salon', 'Massage'],
        'Other': ['Miscellaneous', 'Gifts', 'Donations', 'Repairs', 'Maintenance']
    }
    
    payment_methods = ['Cash', 'Credit Card', 'Debit Card', 'UPI', 'Net Banking']
    
    # Generate dates
    start_date = datetime(2024, 1, 1)
    end_date = datetime(2024, 12, 31)
    
    data = []
    
    for i in range(num_records):
        # Random date
        random_days = random.randint(0, (end_date - start_date).days)
        date = start_date + timedelta(days=random_days)
        
        # Random category
        category = random.choice(list(categories.keys()))
        
        # Random description from category
        description = random.choice(categories[category])
        
        # Random amount (skewed towards smaller amounts)
        amount = round(np.random.exponential(50), 2)
        if amount > 500:  # Cap very large amounts
            amount = round(random.uniform(100, 500), 2)
        
        # Random payment method
        payment_method = random.choice(payment_methods)
        
        data.append({
            'Date': date.strftime('%Y-%m-%d'),
            'Description': description,
            'Category': category,
            'Amount': amount,
            'Payment Method': payment_method
        })
    
    return pd.DataFrame(data)

def save_test_data():
    """Generate and save test data to CSV"""
    df = generate_test_data(200)
    df.to_csv('test_expenses.csv', index=False)
    print("Test data saved to 'test_expenses.csv'")
    print(f"Generated {len(df)} records")
    print("\nSample data:")
    print(df.head())
    print("\nCategory distribution:")
    print(df['Category'].value_counts())

if __name__ == "__main__":
    save_test_data()
