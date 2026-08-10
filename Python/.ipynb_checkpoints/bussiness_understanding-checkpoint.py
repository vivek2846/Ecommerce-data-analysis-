import pandas as pd

# Read the dataset
df = pd.read_csv(r"E:\E commerce sales data analysis\Dataset\train.csv")

# Date range
print("Order Date range:")
print(df['Order Date'].min(), "to", df['Order Date'].max())

# Category breakdown
print("\nCategory counts:")
print(df['Category'].value_counts())

print("\nSub-Category counts:")
print(df['Sub-Category'].value_counts())

# Region and Segment breakdown
print("\nRegion counts:")
print(df['Region'].value_counts())

print("\nSegment counts:")
print(df['Segment'].value_counts())

# Ship Mode breakdown
print("\nShip Mode counts:")
print(df['Ship Mode'].value_counts())

# Uniqueness check 
print("\nUnique Orders:", df['Order ID'].nunique())
print("Unique Customers:", df['Customer ID'].nunique())
print("Unique Products:", df['Product ID'].nunique())
print("Unique States:", df['State'].nunique())
print("Unique Cities:", df['City'].nunique())

# Sales overview 
print("\nSales summary:")
print(df['Sales'].describe())