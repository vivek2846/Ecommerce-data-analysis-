import pandas as pd

# Read the dataset
df = pd.read_csv(r"E:\E commerce sales data analysis\Dataset\train.csv")

# Display first 5 rows
print(df.head())

# Display dataset size
print(df.shape)

# Display column names
print(df.columns.tolist())

# Display dataset information
print(df.info())

# Check missing values
print(df.isnull().sum())

# Check duplicate rows
print(df.duplicated().sum())


# Statistical summary
print(df.describe())
