
import pandas as pd


# EXTRACT
def extract_data(file_path):
    return pd.read_csv(file_path)

# TRANSFORM
def transform_data(data_frame):
    return data_frame.drop_duplicates()

# LOAD
def load_data(data_frame, output_path):
    data_frame.to_csv(output_path, index=False)

# MAIN PIPELINE
def main():

    equipment_df = extract_data("data/raw/equipment.csv")

    print(equipment_df)

    # INSPECT
    print("\nDataset Shape:")
    print(equipment_df.shape)

    print("\nDataset Data Types:")
    print(equipment_df.dtypes)

    print("\nDataset Information:")
    equipment_df.info()

    # TRANSFORM
    print("\nDuplicate Records:")
    print(equipment_df.duplicated().sum())

    clean_df = transform_data(equipment_df)

    print("\nDataset Shape After Removing Duplicates:")
    print(clean_df.shape)

    print("\nRecords With Negative Downtime:")
    print(clean_df[clean_df["downtime_minutes"] < 0])

    valid_statuses = ["Operational", "Faulted", "Maintenance"]

    print("\nRecords With Invalid Status:")
    print(clean_df[~clean_df["status"].isin(valid_statuses)])

    # LOAD
    load_data(clean_df, "data/processed/equipment_cleaned.csv")

    print("\nProcessed Data Exported Successfully")


if __name__ == "__main__":
    main()
