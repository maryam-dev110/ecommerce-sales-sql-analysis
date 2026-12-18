import sqlite3
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Temporary SQL Database banayein
conn = sqlite3.connect(':memory:')
cursor = conn.cursor()

# 2. Sales Table banayein aur Data dalein
cursor.execute('''
CREATE TABLE sales (
    order_id INTEGER,
    product TEXT,
    category TEXT,
    quantity INTEGER,
    price INTEGER
)
''')

sales_data = [
    (1, 'Laptop', 'Electronics', 2, 85000),
    (2, 'Smartphone', 'Electronics', 5, 45000),
    (3, 'Headphones', 'Accessories', 10, 3500),
    (4, 'Office Chair', 'Furniture', 4, 15000),
    (5, 'Smartwatch', 'Accessories', 6, 12000),
    (6, 'Study Table', 'Furniture', 3, 22000),
    (7, 'Tablet', 'Electronics', 3, 55000)
]

cursor.executemany('INSERT INTO sales VALUES (?, ?, ?, ?, ?)', sales_data)
conn.commit()

# 3. SQL Query chala kar Category-wise Total Revenue nikalna
query = '''
SELECT 
    category,
    SUM(quantity) AS total_units_sold,
    SUM(quantity * price) AS total_revenue
FROM sales
GROUP BY category
ORDER BY total_revenue DESC
'''

df = pd.read_sql_query(query, conn)
print("--- Category-Wise Sales Report (via SQL) ---")
print(df)

# 4. Seaborn se Chart banana aur save karna
sns.set_theme(style="whitegrid")
plt.figure(figsize=(8, 5))
sns.barplot(x='category', y='total_revenue', hue='category', data=df, palette='magma', legend=False)
plt.title('Total Revenue by Product Category (SQL + Python)')
plt.xlabel('Product Category')
plt.ylabel('Total Revenue (PKR)')
plt.savefig('revenue_chart.png')
plt.show()

conn.close()
