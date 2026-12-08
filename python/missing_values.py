import pandas as pd

equipment_data = {
    "drive_id": ["D001", "D002", "D003", "D004", "D005"],
    "status": ["Operational", "Faulted", "Faulted", "Operational", "Maintenance"],
    "downtime_minutes": [0, 35, None, 0, None]
}

equipment_df = pd.DataFrame(equipment_data)


clean_df = equipment_df.dropna()

print(clean_df)
print(clean_df.shape)
print(equipment_df.shape)