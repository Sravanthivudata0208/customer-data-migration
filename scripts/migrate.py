import pandas as pd
from sqlalchemy import create_engine
import os

# ----------------- Paths -----------------
base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
customers_path = os.path.join(base_path, 'data', 'customers.csv')
subscriptions_path = os.path.join(base_path, 'data', 'subscriptions.csv')
log_path = os.path.join(base_path, 'data', 'log.txt')

# ----------------- Load CSVs -----------------
customers = pd.read_csv(customers_path)
subscriptions = pd.read_csv(subscriptions_path)

# ----------------- Data Cleaning -----------------
customers = customers.drop_duplicates()
subscriptions = subscriptions.drop_duplicates()

# ----------------- Validation -----------------
# Find invalid subscriptions (CustomerID not in customers)
invalid_subs = subscriptions[~subscriptions['CustomerID'].isin(customers['CustomerID'])]

# Log invalid subscriptions
if not invalid_subs.empty:
    with open(log_path, 'w') as f:
        f.write("Invalid subscriptions (CustomerID not found in customers.csv):\n")
        f.write(invalid_subs.to_string(index=False))
    print(f"{len(invalid_subs)} invalid subscriptions found. See log.txt for details.")
else:
    print("All subscriptions are valid.")

# Keep only valid subscriptions
subscriptions = subscriptions[subscriptions['CustomerID'].isin(customers['CustomerID'])]

# ----------------- Save to SQLite -----------------
engine = create_engine(f'sqlite:///{os.path.join(base_path, "data", "customer_db.sqlite")}')
customers.to_sql('customers', con=engine, if_exists='replace', index=False)
subscriptions.to_sql('subscriptions', con=engine, if_exists='replace', index=False)

print("Data cleaned, validated, and migrated to SQLite successfully!")