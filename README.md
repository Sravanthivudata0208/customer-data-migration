# Customer Data Migration Project

This project simulates migrating customer and subscription data from CSV files into a SQLite database.

## Features
- Reads `customers.csv` and `subscriptions.csv`
- Cleans duplicates and validates subscriptions
- Logs invalid subscriptions (if any)
- Saves data to SQLite (`customer_db.sqlite`)
