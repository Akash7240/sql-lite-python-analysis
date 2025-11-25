import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load SQLite database
conn = sqlite3.connect("sales_data.db")

# 2. Run basic SQL query
query = """
SELECT 
    product, 
    SUM(quantity) AS total_qty, 
    SUM(quantity * price) AS revenue
FROM sales
GROUP BY product
"""

# 3. Load results into pandas DataFrame
df = pd.read_sql_query(query, conn)

# Close the connection
conn.close()

# 4. Print results
print(df)

# 5. Plot bar chart (Revenue by product)
df.plot(kind='bar', x='product', y='revenue')

plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")

# 6. Save chart (optional)
plt.savefig("sales_chart.png")

# Show plot
plt.show()
