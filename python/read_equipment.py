import csv

with open("data/raw/equipment.csv", "r") as file:

    drives_data = csv.DictReader(file)

    for row in drives_data:
      print(f"Drive: {row['drive_id']} | Floor: {row['floor']} | Status: {row['status']} | Downtime: {row['downtime_minutes']}")