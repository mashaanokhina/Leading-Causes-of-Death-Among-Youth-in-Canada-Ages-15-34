import os
import pandas as pd

folder_path = r"D:\Analytics\projects powerbi\Deathnumbers"
csv_files = [file for file in os.listdir(folder_path) if file.endswith('.csv')]
print(f"Found {len(csv_files)} CSV files")

merged_df = pd.concat([
    pd.read_csv(os.path.join(folder_path, file)).assign(source_file=file)
    for file in csv_files
], ignore_index=True)

# Rename first column to 'Disease'
merged_df.rename(columns={merged_df.columns[0]: 'Disease'}, inplace=True)

# Identify year columns
year_columns = [col for col in merged_df.columns if col not in ['Disease', 'source_file']]

# Melt the DataFrame
df_melted = merged_df.melt(
    id_vars=['Disease', 'source_file'],
    value_vars=year_columns,
    var_name='Year',
    value_name='Deaths_melted'
)

print(df_melted.columns.tolist())
