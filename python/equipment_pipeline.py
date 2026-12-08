import pandas as pd

# Extract: Reading equipment data from CSV

equipment_df = pd.read_csv("data/raw/equipment.csv")

# Displaying extracted data

print(equipment_df)

# INSPECT: Understanding the extracted data

print("\nDataset Shape, numbers of ROWS and COLUMNS:")
print(equipment_df.shape)

print("\nDataset Data Types:")
print(equipment_df.dtypes)

print("\nDataset Information:")
equipment_df.info()

# TRANSFORM: Checking for duplicate records

print("\nDuplicate Records:")
print(equipment_df.duplicated().sum())

# TRANSFORM: Remove duplicate records

clean_df = equipment_df.drop_duplicates()

print("\nDataset Shape After Removing Duplicates")
print(clean_df.shape)

print("\nRecords With Negative Downtime:")
print(clean_df[clean_df["downtime_minutes"] < 0])