import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv(r"E:\E commerce sales data analysis\Dataset\Cleaned_train.csv")
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

sns.set_style('whitegrid')

# Chart 1: Sales distribution (histogram) 
plt.figure(figsize=(8,5))
sns.histplot(df['Sales'], bins=50, kde=True)
plt.title('Distribution of Sales')
plt.xlabel('Sales')
plt.ylabel('Count')
plt.savefig(r"E:\E commerce sales data analysis\Images\sales_distribution.png", dpi=150, bbox_inches='tight')
plt.show()

# Chart 2: Sales boxplot (to see outliers visually) 
plt.figure(figsize=(8,3))
sns.boxplot(x=df['Sales'])
plt.title('Sales Boxplot')
plt.savefig(r"E:\E commerce sales data analysis\Images\sales_boxplot.png", dpi=150, bbox_inches='tight')
plt.show()

# Chart 3: Orders by Category
plt.figure(figsize=(7,5))
df['Category'].value_counts().plot(kind='bar', color='steelblue')
plt.title('Number of Orders by Category')
plt.xlabel('Category')
plt.ylabel('Order Count')
plt.xticks(rotation=0)
plt.savefig(r"E:\E commerce sales data analysis\Images\orders_by_category.png", dpi=150, bbox_inches='tight')
plt.show()

# Chart 4: Orders by Region
plt.figure(figsize=(7,5))
df['Region'].value_counts().plot(kind='bar', color='seagreen')
plt.title('Number of Orders by Region')
plt.xlabel('Region')
plt.ylabel('Order Count')
plt.xticks(rotation=0)
plt.savefig(r"E:\E commerce sales data analysis\Images\orders_by_region.png", dpi=150, bbox_inches='tight')
plt.show()

# Chart 5: Orders by Segment
plt.figure(figsize=(6,5))
df['Segment'].value_counts().plot(kind='bar', color='indianred')
plt.title('Number of Orders by Segment')
plt.xlabel('Segment')
plt.ylabel('Order Count')
plt.xticks(rotation=0)
plt.savefig(r"E:\E commerce sales data analysis\Images\orders_by_segment.png", dpi=150, bbox_inches='tight')
plt.show()

# Chart 6: Ship Mode distribution
plt.figure(figsize=(7,5))
df['Ship Mode'].value_counts().plot(kind='bar', color='goldenrod')
plt.title('Orders by Ship Mode')
plt.xlabel('Ship Mode')
plt.ylabel('Order Count')
plt.xticks(rotation=0)
plt.savefig(r"E:\E commerce sales data analysis\Images\orders_by_shipmode.png", dpi=150, bbox_inches='tight')
plt.show()