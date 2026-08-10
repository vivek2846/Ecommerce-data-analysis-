import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv(r"E:\E commerce sales data analysis\Dataset\Cleaned_train.csv")
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

sns.set_style('whitegrid')

# 1. Total Sales by Category
sales_by_category = df.groupby('Category')['Sales'].sum().sort_values(ascending=False)
print("Total Sales by Category:\n", sales_by_category, "\n")

plt.figure(figsize=(7,5))
sales_by_category.plot(kind='bar', color='steelblue')
plt.title('Total Sales by Category')
plt.ylabel('Total Sales ($)')
plt.xticks(rotation=0)
plt.savefig(r"E:\E commerce sales data analysis\Images\sales_by_category.png", dpi=150, bbox_inches='tight')
plt.show()

# 2. Total Sales by Sub-Category
sales_by_subcat = df.groupby('Sub-Category')['Sales'].sum().sort_values(ascending=False)
print("Total Sales by Sub-Category:\n", sales_by_subcat, "\n")

plt.figure(figsize=(10,6))
sales_by_subcat.plot(kind='bar', color='mediumpurple')
plt.title('Total Sales by Sub-Category')
plt.ylabel('Total Sales ($)')
plt.xticks(rotation=75)
plt.tight_layout()
plt.savefig(r"E:\E commerce sales data analysis\Images\sales_by_subcategory.png", dpi=150, bbox_inches='tight')
plt.show()

# 3. Total Sales by Region
sales_by_region = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
print("Total Sales by Region:\n", sales_by_region, "\n")

plt.figure(figsize=(7,5))
sales_by_region.plot(kind='bar', color='seagreen')
plt.title('Total Sales by Region')
plt.ylabel('Total Sales ($)')
plt.xticks(rotation=0)
plt.savefig(r"E:\E commerce sales data analysis\Images\sales_by_region.png", dpi=150, bbox_inches='tight')
plt.show()

# 4. Total Sales by Segment 
sales_by_segment = df.groupby('Segment')['Sales'].sum().sort_values(ascending=False)
print("Total Sales by Segment:\n", sales_by_segment, "\n")

plt.figure(figsize=(6,5))
sales_by_segment.plot(kind='bar', color='indianred')
plt.title('Total Sales by Segment')
plt.ylabel('Total Sales ($)')
plt.xticks(rotation=0)
plt.savefig(r"E:\E commerce sales data analysis\Images\sales_by_segment.png", dpi=150, bbox_inches='tight')
plt.show()

# 5. Average Order Value by Category 
avg_sales_by_category = df.groupby('Category')['Sales'].mean().sort_values(ascending=False)
print("Average Sales per line item by Category:\n", avg_sales_by_category, "\n")

# 6. Category performance across Regions (cross-tab) 
category_region = df.groupby(['Region', 'Category'])['Sales'].sum().unstack()
print("Category Sales by Region:\n", category_region, "\n")

plt.figure(figsize=(9,6))
category_region.plot(kind='bar', stacked=True, colormap='viridis')
plt.title('Category Sales within Each Region')
plt.ylabel('Total Sales ($)')
plt.xticks(rotation=0)
plt.legend(title='Category')
plt.tight_layout()
plt.savefig(r"E:\E commerce sales data analysis\Images\category_by_region.png", dpi=150, bbox_inches='tight')
plt.show()