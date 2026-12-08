import pandas as pd

equipment_df = pd.read_csv("data/raw/equipment.csv")

# print(equipment_df.head())
# print(equipment_df.shape)
# print(equipment_df.columns)
# equipment_df.info()


# print(equipment_df.dtypes)
# print(equipment_df["downtime_minutes"].dtype)
# print("Average", equipment_df["downtime_minutes"].mean())


print(equipment_df.dtypes)
equipment_df["downtime_minutes"] = equipment_df["downtime_minutes"].astype("float64") 
print(equipment_df.dtypes)
print("Average", equipment_df["downtime_minutes"].mean())
