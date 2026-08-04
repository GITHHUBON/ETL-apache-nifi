import pandas as pd
import glob
import os

# Folder containing the Excel files
input_folder = r"**************"

# Output file
output_file = r"**************"

# Create the output folder if it doesn't exist
os.makedirs(os.path.dirname(output_file), exist_ok=True)

# Find all Excel files
files = glob.glob(os.path.join(input_folder, "*.xlsx"))

if not files:
    print("No Excel files found.")
    exit()

df_list = []

for file in files:
    print(f"Reading: {os.path.basename(file)}")
    df = pd.read_excel(file)
    df_list.append(df)

# Merge all Excel files
result = pd.concat(df_list, ignore_index=True)

# Save the consolidated file
result.to_excel(output_file, index=False)

print("================================")
print("Consolidation completed!")
print(f"Files processed: {len(files)}")
print(f"Output: {output_file}")
print("================================")