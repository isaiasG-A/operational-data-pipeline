import json

with open("data/raw/equipment_batch.json") as file:
    equipment_data = json.load(file)




print(f"Batch ID: {equipment_data["batch_id"]}")

for equipment in equipment_data["equipment"]:
    print(f"Drive: {equipment['drive_id']} | Floor: {equipment['floor']} | Status: {equipment['status']} | Downtime: {equipment['downtime_minutes']}")