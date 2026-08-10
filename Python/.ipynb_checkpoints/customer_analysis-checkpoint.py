import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv(r"E:\E commerce sales data analysis\Dataset\Cleaned_train.csv")
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

sns.set_style('whitegrid')

# 1. Top 20 customers by total Sales
top_customers = df.groupby(['Customer ID', 'Customer Name'])['Sales'].sum().sort_values(ascending=False).head(20)
print("Top 20 Customers by Sales:\n", top_customers, "\n")

plt.figure(figsize=(9,8))
top_customers.head(10).sort_values().plot(kind='barh', color='steelblue')
plt.title('Top 10 Customers by Total Sales')
plt.xlabel('Total Sales ($)')
plt.tight_layout()
plt.savefig(r"E:\E commerce sales data analysis\Images\top10_customers.png", dpi=150, bbox_inches='tight')
plt.show()

# 2. Order frequency per customer (how many times do they order?) 
order_freq = df.groupby('Customer ID')['Order ID'].nunique().sort_values(ascending=False)
print("Order frequency stats:\n", order_freq.describe(), "\n")
print("Top 10 most frequent customers:\n", order_freq.head(10), "\n")

plt.figure(figsize=(8,5))
sns.histplot(order_freq, bins=20, color='mediumpurple')
plt.title('Distribution of Order Frequency per Customer')
plt.xlabel('Number of Orders')
plt.ylabel('Number of Customers')
plt.savefig(r"E:\E commerce sales data analysis\Images\order_frequency_distribution.png", dpi=150, bbox_inches='tight')
plt.show()

# 3. One-time vs Repeat customers
one_time = (order_freq == 1).sum()
repeat = (order_freq > 1).sum()
print(f"One-time customers: {one_time}")
print(f"Repeat customers: {repeat}")
print(f"Repeat customer rate: {round(repeat / (one_time + repeat) * 100, 2)}%\n")

plt.figure(figsize=(5,5))
plt.pie([one_time, repeat], labels=['One-time', 'Repeat'], autopct='%1.1f%%', colors=['lightcoral','seagreen'])
plt.title('One-time vs Repeat Customers')
plt.savefig(r"E:\E commerce sales data analysis\Images\repeat_vs_onetime.png", dpi=150, bbox_inches='tight')
plt.show()

# 4. Average order value by customer, joined with Segment
customer_value = df.groupby(['Customer ID', 'Segment'])['Sales'].agg(['sum','mean','count']).reset_index()
customer_value.columns = ['Customer ID', 'Segment', 'Total Sales', 'Avg Sales', 'Order Lines']
print("Customer value sample:\n", customer_value.sort_values('Total Sales', ascending=False).head(10), "\n")

# 5. Simple RFM-style view (Recency, Frequency, Monetary)
snapshot_date = df['Order Date'].max() + pd.Timedelta(days=1)

rfm = df.groupby('Customer ID').agg(
    Recency=('Order Date', lambda x: (snapshot_date - x.max()).days),
    Frequency=('Order ID', 'nunique'),
    Monetary=('Sales', 'sum')
).reset_index()

print("RFM sample (first 10 customers):\n", rfm.head(10), "\n")
print("RFM summary stats:\n", rfm.describe(), "\n")

# Identify best customers: low Recency, high Frequency, high Monetary
top_rfm_customers = rfm.sort_values(['Monetary','Frequency'], ascending=[False, False]).head(10)
print("Top 10 customers by RFM (Monetary + Frequency):\n", top_rfm_customers, "\n")