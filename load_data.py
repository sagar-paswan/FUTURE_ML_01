import os
import pandas as pd
import zipfile

# Folder where your dataset is stored
folder_path = r"C:\Users\Computer\Desktop\Sales Forecasting\archive"

# Step 1: Check if there is a ZIP file in the folder
zip_files = [f for f in os.listdir(folder_path) if f.lower().endswith('.zip')]

if zip_files:
    zip_path = os.path.join(folder_path, zip_files[0])
    print(f"Unzipping file: {zip_path}")

    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(folder_path)

# Step 2: Find the first CSV file after extraction
csv_files = [f for f in os.listdir(folder_path) if f.lower().endswith('.csv')]

if not csv_files:
    raise FileNotFoundError("No CSV file found in the archive folder after extraction.")

# Step 3: Load the CSV into Pandas
file_path = os.path.join(folder_path, csv_files[0])
print(f"Loading CSV: {file_path}")

df = pd.read_csv(file_path, encoding='latin1')

print(df.head())
