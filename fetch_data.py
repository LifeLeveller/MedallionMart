import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

np.random.seed(42)
random.seed(42)

# ============================================================
# CUSTOMERS TABLE - Has duplicates, nulls, and quality issues
# ============================================================
customers_data = []
for i in range(1, 101):
    customers_data.append({
        'customer_id': i,
        'first_name': np.random.choice(['John', 'Jane', 'Mike', 'Sarah', 'David', 'Emma', 'Alex', 'Lisa', 'Tom', 'Amy']),
        'last_name': np.random.choice(['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Rodriguez', 'Martinez']),
        'email': f'customer{i}@example.com' if i % 10 != 0 else None,  # 10% have null emails
        'signup_date': datetime.now() - timedelta(days=random.randint(1, 1000)),
        'country': np.random.choice(['USA', 'Canada', 'UK', 'Australia', None], p=[0.4, 0.2, 0.2, 0.1, 0.1]),
        'is_active': np.random.choice([True, False], p=[0.7, 0.3])
    })

# Add some intentional duplicates (customer signed up twice)
for i in range(5):
    duplicate = customers_data[i].copy()
    duplicate['customer_id'] = 100 + i + 1
    customers_df = pd.DataFrame(customers_data)
    duplicate['email'] = customers_df.iloc[i]['email']
    customers_data.append(duplicate)

customers_df = pd.DataFrame(customers_data)

# ============================================================
# PRODUCTS TABLE - Simple reference table
# ============================================================
products_data = []
categories = ['Electronics', 'Clothing', 'Home', 'Sports', 'Books', 'Toys']
for i in range(1, 51):
    products_data.append({
        'product_id': i,
        'product_name': f'Product {i}',
        'category': np.random.choice(categories),
        'price': round(np.random.uniform(10, 500), 2),
        'cost': round(np.random.uniform(5, 250), 2),
        'created_date': datetime.now() - timedelta(days=random.randint(1, 2000))
    })

products_df = pd.DataFrame(products_data)

# ============================================================
# ORDERS TABLE - Has nulls, duplicates, data quality issues
# ============================================================
orders_data = []
for i in range(1, 501):
    customer_id = np.random.randint(1, 106)  # Note: goes beyond 100 to test edge cases
    order_date = datetime.now() - timedelta(days=random.randint(1, 365))
    
    orders_data.append({
        'order_id': i,
        'customer_id': customer_id if i % 20 != 0 else None,  # 5% have null customer_id
        'order_date': order_date,
        'order_total': round(np.random.uniform(20, 1000), 2),
        'status': np.random.choice(['completed', 'pending', 'cancelled', 'returned'], p=[0.6, 0.2, 0.1, 0.1]),
        'payment_method': np.random.choice(['credit_card', 'paypal', 'apple_pay', None], p=[0.5, 0.3, 0.1, 0.1])
    })

# Add duplicate orders (same customer same date same amount)
for i in range(3):
    duplicate = orders_data[i].copy()
    duplicate['order_id'] = 500 + i + 1
    orders_data.append(duplicate)

orders_df = pd.DataFrame(orders_data)

# ============================================================
# ORDER_ITEMS TABLE - Line items in orders
# ============================================================
order_items_data = []
item_id = 1
for order_id in orders_df['order_id']:
    order = orders_df[orders_df['order_id'] == order_id].iloc[0]
    num_items = random.randint(1, 5)
    
    for _ in range(num_items):
        product_id = random.randint(1, 50)
        product = products_df[products_df['product_id'] == product_id].iloc[0]
        quantity = random.randint(1, 10)
        
        order_items_data.append({
            'order_item_id': item_id,
            'order_id': order_id,
            'product_id': product_id,
            'quantity': quantity,
            'unit_price': product['price'],
            'line_total': quantity * product['price']
        })
        item_id += 1

order_items_df = pd.DataFrame(order_items_data)

# ============================================================
# CUSTOMER_ACTIVITY TABLE - Events over time (for window functions)
# ============================================================
activity_data = []
activity_id = 1
for customer_id in range(1, 101):
    num_events = random.randint(5, 50)
    for _ in range(num_events):
        event_date = datetime.now() - timedelta(days=random.randint(1, 365))
        activity_data.append({
            'activity_id': activity_id,
            'customer_id': customer_id,
            'event_date': event_date,
            'event_type': np.random.choice(['page_view', 'add_to_cart', 'purchase', 'logout']),
            'session_duration_minutes': random.randint(1, 120) if random.random() > 0.2 else None
        })
        activity_id += 1

activity_df = pd.DataFrame(activity_data)

# ============================================================
# RETURNS TABLE - For testing joins and case statements
# ============================================================
returns_data = []
for i in range(1, 51):
    returns_data.append({
        'return_id': i,
        'order_id': np.random.randint(1, 500),
        'product_id': np.random.randint(1, 50),
        'return_date': datetime.now() - timedelta(days=random.randint(1, 365)),
        'reason': np.random.choice(['defective', 'wrong_item', 'not_as_described', 'changed_mind']),
        'refund_amount': round(np.random.uniform(10, 500), 2)
    })

returns_df = pd.DataFrame(returns_data)

# ============================================================
# Save all tables
# ============================================================
customers_df.to_csv('data/shopify/customers.csv', index=False)
products_df.to_csv('data/shopify/products.csv', index=False)
orders_df.to_csv('data/shopify/orders.csv', index=False)
order_items_df.to_csv('data/shopify/order_items.csv', index=False)
activity_df.to_csv('data/shopify/customer_activity.csv', index=False)
returns_df.to_csv('data/shopify/returns.csv', index=False)

print("Dataset generated successfully!")
print(f"Customers: {len(customers_df)}")
print(f"Products: {len(products_df)}")
print(f"Orders: {len(orders_df)}")
print(f"Order Items: {len(order_items_df)}")
print(f"Customer Activity: {len(activity_df)}")
print(f"Returns: {len(returns_df)}")