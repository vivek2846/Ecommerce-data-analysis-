import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv(r"E:\E commerce sales data analysis\Dataset\Cleaned_train.csv")
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

sns.set_style('whitegrid')

# 1. Sales by State (top 10) 
sales_by_state = df.groupby('State')['Sales'].sum().sort_values(ascending=False)
print("Top 10 States by Sales:\n", sales_by_state.head(10), "\n")
print("Bottom 10 States by Sales:\n", sales_by_state.tail(10), "\n")

plt.figure(figsize=(9,6))
sales_by_state.head(10).sort_values().plot(kind='barh', color='steelblue')
plt.title('Top 10 States by Total Sales')
plt.xlabel('Total Sales ($)')
plt.tight_layout()
plt.savefig(r"E:\E commerce sales data analysis\Images\top10_states.png", dpi=150, bbox_inches='tight')
plt.show()

# 2. Sales by City (top 10)
sales_by_city = df.groupby('City')['Sales'].sum().sort_values(ascending=False)
print("Top 10 Cities by Sales:\n", sales_by_city.head(10), "\n")

plt.figure(figsize=(9,6))
sales_by_city.head(10).sort_values().plot(kind='barh', color='mediumseagreen')
plt.title('Top 10 Cities by Total Sales')
plt.xlabel('Total Sales ($)')
plt.tight_layout()
plt.savefig(r"E:\E commerce sales data analysis\Images\top10_cities.png", dpi=150, bbox_inches='tight')
plt.show()

# 3. Segment performance: total sales + average order value 
segment_summary = df.groupby('Segment').agg(
    total_sales=('Sales', 'sum'),
    order_count=('Order ID', 'nunique'),
    avg_sales=('Sales', 'mean')
).sort_values('total_sales', ascending=False)
print("Segment Summary:\n", segment_summary, "\n")

plt.figure(figsize=(7,5))
segment_summary['total_sales'].plot(kind='bar', color='indianred')
plt.title('Total Sales by Segment')
plt.ylabel('Total Sales ($)')
plt.xticks(rotation=0)
plt.savefig(r"E:\E commerce sales data analysis\Images\segment_summary.png", dpi=150, bbox_inches='tight')
plt.show()

# 4. Category performance within each Segment 
segment_category = df.groupby(['Segment', 'Category'])['Sales'].sum().unstack()
print("Category Sales within each Segment:\n", segment_category, "\n")

plt.figure(figsize=(8,6))
segment_category.plot(kind='bar', stacked=True, colormap='viridis')
plt.title('Category Sales within Each Segment')
plt.ylabel('Total Sales ($)')
plt.xticks(rotation=0)
plt.legend(title='Category')
plt.tight_layout()
plt.savefig(r"E:\E commerce sales data analysis\Images\category_by_segment.png", dpi=150, bbox_inches='tight')
plt.show()

# 5. Region x Segment cross analysis 
region_segment = df.groupby(['Region', 'Segment'])['Sales'].sum().unstack()
print("Sales by Region and Segment:\n", region_segment, "\n")

plt.figure(figsize=(8,6))
region_segment.plot(kind='bar', colormap='plasma')
plt.title('Sales by Region and Segment')
plt.ylabel('Total Sales ($)')
plt.xticks(rotation=0)
plt.legend(title='Segment')
plt.tight_layout()
plt.savefig(r"E:\E commerce sales data analysis\Images\region_segment.png", dpi=150, bbox_inches='tight')
plt.show()