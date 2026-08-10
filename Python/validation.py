import pandas as pd

# Load the CLEANED dataset 
df = pd.read_csv(r"E:\E commerce sales data analysis\Dataset\Cleaned_train.csv")

# Step 1: Confirm data types are correct 
print(df.dtypes)

# Order Date / Ship Date will show as 'object' when reloaded from CSV
# because CSV files don't store datetime type - only text.
# Convert them again here for this session:
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

# Step 2: Re-check for any remaining missing values
print("\nMissing values after cleaning:")
print(df.isnull().sum())

# Step 3: Check date range makes sense 
print("\nOrder Date range:", df['Order Date'].min(), "to", df['Order Date'].max())
print("Ship Date range:", df['Ship Date'].min(), "to", df['Ship Date'].max())

# Step 4: Check Shipping Duration for anomalies 
print("\nShipping Duration summary:")
print(df['Shipping Duration'].describe())

# Negative shipping duration would mean Ship Date is before Order Date - a data error
negative_shipping = df[df['Shipping Duration'] < 0]
print("\nRows with negative shipping duration:", len(negative_shipping))

# Step 5: Check Sales for outliers
print("\nSales outlier check:")
Q1 = df['Sales'].quantile(0.25)
Q3 = df['Sales'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

outliers = df[(df['Sales'] < lower_bound) | (df['Sales'] > upper_bound)]
print("Number of outlier rows in Sales:", len(outliers))
print("Outlier boundary: below", round(lower_bound,2), "or above", round(upper_bound,2))

# Step 6: Check for negative or zero Sales (shouldn't exist)
print("\nRows with Sales <= 0:", len(df[df['Sales'] <= 0]))

# Step 7: Check category/region text consistency 
print("\nUnique Category values:", df['Category'].unique())
print("Unique Region values:", df['Region'].unique())