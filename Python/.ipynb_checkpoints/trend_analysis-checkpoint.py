import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv(r"E:\E commerce sales data analysis\Dataset\Cleaned_train.csv")
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

sns.set_style('whitegrid')

# 1. Yearly Sales Trend 
yearly_sales = df.groupby('Order Year')['Sales'].sum()
print("Yearly Sales:\n", yearly_sales, "\n")

plt.figure(figsize=(7,5))
yearly_sales.plot(kind='bar', color='steelblue')
plt.title('Total Sales by Year')
plt.ylabel('Total Sales ($)')
plt.xticks(rotation=0)
plt.savefig(r"E:\E commerce sales data analysis\Images\yearly_sales.png", dpi=150, bbox_inches='tight')
plt.show()

# 2. Monthly Sales Trend (across all years combined, chronological) 
df['YearMonth'] = df['Order Date'].dt.to_period('M')
monthly_sales = df.groupby('YearMonth')['Sales'].sum()
print("Monthly Sales:\n", monthly_sales, "\n")

plt.figure(figsize=(14,5))
monthly_sales.plot(kind='line', marker='o', color='darkorange')
plt.title('Monthly Sales Trend (2015-2018)')
plt.xlabel('Month')
plt.ylabel('Total Sales ($)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(r"E:\E commerce sales data analysis\Images\monthly_sales_trend.png", dpi=150, bbox_inches='tight')
plt.show()

# 3. Seasonality: Average Sales by Month (across all years, to see repeating pattern) 
month_seasonality = df.groupby('Order Month')['Sales'].sum()
print("Sales by Month Number (seasonality):\n", month_seasonality, "\n")

plt.figure(figsize=(8,5))
month_seasonality.plot(kind='bar', color='mediumseagreen')
plt.title('Total Sales by Month (Seasonality Check)')
plt.xlabel('Month (1=Jan, 12=Dec)')
plt.ylabel('Total Sales ($)')
plt.xticks(rotation=0)
plt.savefig(r"E:\E commerce sales data analysis\Images\monthly_seasonality.png", dpi=150, bbox_inches='tight')
plt.show()

# 4. Sales by Weekday 
weekday_order = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
weekday_sales = df.groupby('Order Weekday')['Sales'].sum().reindex(weekday_order)
print("Sales by Weekday:\n", weekday_sales, "\n")

plt.figure(figsize=(8,5))
weekday_sales.plot(kind='bar', color='indianred')
plt.title('Total Sales by Weekday')
plt.ylabel('Total Sales ($)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(r"E:\E commerce sales data analysis\Images\weekday_sales.png", dpi=150, bbox_inches='tight')
plt.show()

# 5. Category trend over time (which category is growing/shrinking)
category_trend = df.groupby(['YearMonth', 'Category'])['Sales'].sum().unstack()
print("Category trend by month:\n", category_trend.tail(), "\n")

plt.figure(figsize=(14,6))
category_trend.plot(ax=plt.gca())
plt.title('Category Sales Trend Over Time')
plt.xlabel('Month')
plt.ylabel('Total Sales ($)')
plt.xticks(rotation=45)
plt.legend(title='Category')
plt.tight_layout()
plt.savefig(r"E:\E commerce sales data analysis\Images\category_trend_over_time.png", dpi=150, bbox_inches='tight')
plt.show()