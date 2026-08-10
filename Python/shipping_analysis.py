import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv(r"E:\E commerce sales data analysis\Dataset\Cleaned_train.csv")
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

sns.set_style('whitegrid')

# 1. Ship Mode distribution (counts)
ship_mode_counts = df['Ship Mode'].value_counts()
print("Ship Mode counts:\n", ship_mode_counts, "\n")

plt.figure(figsize=(7,5))
ship_mode_counts.plot(kind='bar', color='goldenrod')
plt.title('Orders by Ship Mode')
plt.ylabel('Order Count')
plt.xticks(rotation=0)
plt.savefig(r"E:\E commerce sales data analysis\Images\shipmode_counts.png", dpi=150, bbox_inches='tight')
plt.show()

# 2. Average Shipping Duration by Ship Mode
avg_duration_by_mode = df.groupby('Ship Mode')['Shipping Duration'].mean().sort_values()
print("Average Shipping Duration by Ship Mode (days):\n", avg_duration_by_mode, "\n")

plt.figure(figsize=(7,5))
avg_duration_by_mode.plot(kind='bar', color='steelblue')
plt.title('Average Shipping Duration by Ship Mode')
plt.ylabel('Days')
plt.xticks(rotation=0)
plt.savefig(r"E:\E commerce sales data analysis\Images\avg_shipping_duration.png", dpi=150, bbox_inches='tight')
plt.show()

# 3. Shipping Duration distribution (overall) 
plt.figure(figsize=(8,5))
sns.histplot(df['Shipping Duration'], bins=15, color='mediumseagreen')
plt.title('Distribution of Shipping Duration')
plt.xlabel('Days')
plt.savefig(r"E:\E commerce sales data analysis\Images\shipping_duration_distribution.png", dpi=150, bbox_inches='tight')
plt.show()

# 4. Average Shipping Duration by Region
avg_duration_by_region = df.groupby('Region')['Shipping Duration'].mean().sort_values()
print("Average Shipping Duration by Region (days):\n", avg_duration_by_region, "\n")

plt.figure(figsize=(7,5))
avg_duration_by_region.plot(kind='bar', color='indianred')
plt.title('Average Shipping Duration by Region')
plt.ylabel('Days')
plt.xticks(rotation=0)
plt.savefig(r"E:\E commerce sales data analysis\Images\shipping_duration_by_region.png", dpi=150, bbox_inches='tight')
plt.show()

# 5. Does Ship Mode relate to order value? (bigger orders shipped faster?) 
sales_by_shipmode = df.groupby('Ship Mode')['Sales'].mean().sort_values(ascending=False)
print("Average Sales by Ship Mode:\n", sales_by_shipmode, "\n")

# 6. Ship Mode preference by Segment
shipmode_segment = df.groupby(['Segment', 'Ship Mode'])['Order ID'].nunique().unstack()
print("Ship Mode usage by Segment:\n", shipmode_segment, "\n")

plt.figure(figsize=(8,6))
shipmode_segment.plot(kind='bar', stacked=True, colormap='viridis')
plt.title('Ship Mode Preference by Segment')
plt.ylabel('Order Count')
plt.xticks(rotation=0)
plt.legend(title='Ship Mode')
plt.tight_layout()
plt.savefig(r"E:\E commerce sales data analysis\Images\shipmode_by_segment.png", dpi=150, bbox_inches='tight')
plt.show()