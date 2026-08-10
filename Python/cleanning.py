import pandas as pd

# Read the RAW dataset
df = pd.read_csv(r"E:\E commerce sales data analysis\Dataset\train.csv")

# Step 1: Remove duplicates
print("Duplicates before:", df.duplicated().sum())
df = df.drop_duplicates()
print("Duplicates after:", df.duplicated().sum())

# Step 2: Convert date columns to proper datetime
df['Order Date'] = pd.to_datetime(df['Order Date'], format='%d/%m/%Y')
df['Ship Date'] = pd.to_datetime(df['Ship Date'], format='%d/%m/%Y')

# Step 3: Handle missing Postal Codes
print("Missing postal codes:", df['Postal Code'].isnull().sum())
df['Postal Code'] = df['Postal Code'].fillna(0)

# Step 4: Create helpful new columns for later trend analysis
df['Order Year'] = df['Order Date'].dt.year
df['Order Month'] = df['Order Date'].dt.month
df['Order Weekday'] = df['Order Date'].dt.day_name()

# Step 5: Create a Shipping Duration column (bonus, useful for Day 12) 
df['Shipping Duration'] = (df['Ship Date'] - df['Order Date']).dt.days

# Step 6: Save cleaned dataset 
df.to_csv(r"E:\E commerce sales data analysis\Dataset\Cleaned_train.csv", index=False)
print("Cleaned dataset saved successfully!")

# Step 7: Quick check of the cleaned data 
print(df[['Order Date', 'Ship Date', 'Order Year', 'Order Month', 'Order Weekday', 'Shipping Duration']].head())