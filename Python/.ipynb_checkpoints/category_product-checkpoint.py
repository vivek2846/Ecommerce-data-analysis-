import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv(r"E:\E commerce sales data analysis\Dataset\Cleaned_train.csv")
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

sns.set_style('whitegrid')

# 1. Top 10 best-selling products (by total Sales) 
top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10)
print("Top 10 Products by Sales:\n", top_products, "\n")

plt.figure(figsize=(9,6))
top_products.sort_values().plot(kind='barh', color='steelblue')
plt.title('Top 10 Best-Selling Products')
plt.xlabel('Total Sales ($)')
plt.tight_layout()
plt.savefig(r"E:\E commerce sales data analysis\Images\top10_products.png", dpi=150, bbox_inches='tight')
plt.show()

# 2. Bottom 10 products (lowest sales, but still ordered at least once) 
bottom_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=True).head(10)
print("Bottom 10 Products by Sales:\n", bottom_products, "\n")

# 3. Top 10 Sub-Categories by total Sales (clearer than 1800+ individual products) 
top_subcat = df.groupby('Sub-Category')['Sales'].sum().sort_values(ascending=False)
print("All Sub-Categories ranked by Sales:\n", top_subcat, "\n")

plt.figure(figsize=(9,6))
top_subcat.sort_values().plot(kind='barh', color='mediumpurple')
plt.title('Sub-Category Performance (Total Sales)')
plt.xlabel('Total Sales ($)')
plt.tight_layout()
plt.savefig(r"E:\E commerce sales data analysis\Images\subcategory_ranked.png", dpi=150, bbox_inches='tight')
plt.show()

# 4. Average order value by Category 
avg_order_value = df.groupby('Category')['Sales'].mean().sort_values(ascending=False)
print("Average Sales per line item by Category:\n", avg_order_value, "\n")

# 5. Number of orders per product (popularity, not just revenue) 
order_count_per_product = df.groupby('Product Name')['Order ID'].nunique().sort_values(ascending=False).head(10)
print("Top 10 Most Frequently Ordered Products:\n", order_count_per_product, "\n")

# 6. Products that are high-revenue but low-frequency (premium/bulk items) 
product_summary = df.groupby('Product Name').agg(
    total_sales=('Sales', 'sum'),
    order_count=('Order ID', 'nunique')
).reset_index()

product_summary['avg_sales_per_order'] = product_summary['total_sales'] / product_summary['order_count']
premium_products = product_summary.sort_values('avg_sales_per_order', ascending=False).head(10)
print("Top 10 Highest Average-Value Products:\n", premium_products, "\n")