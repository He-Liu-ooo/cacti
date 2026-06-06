# This file can collect data from output.csv. (是那个有cache size和nbanks的大表)
# Grap [cache size] and [nbanks], put all legal data into [user def]_[cachesize]_[nbanks].csv
# All .csv are in ../myoutput/matlab/data

import pandas as pd
import os

proj_name = "all-nbfixed"
file_path = f'../input/{proj_name}.csv'
output_directory = f'../my_output/data/{proj_name}/'

max_area = 500  # maximum area

data = pd.read_csv(file_path)

# Ensure there are no invalid rows or missing values
data = data.dropna(subset=['cache_sz (Gb)', 'nbanks', 'Total area method3 (mm^2)', 'TSV BW(Byte/s)'])

# Create the directory if it doesn't exist
os.makedirs(output_directory, exist_ok=True)

for cache_sz, nbanks in data[['cache_sz (Gb)', 'nbanks']].drop_duplicates().values:
    # Filter data for the current combination of cache_sz and nbanks
    filtered_data = data[(data['cache_sz (Gb)'] == cache_sz) & (data['nbanks'] == nbanks)]
    
    filtered_data = filtered_data[filtered_data['Total area method3 (mm^2)'] <= max_area]
    
    # If there is no valid data after the area filter, skip the current iteration
    if filtered_data.empty:
        continue
    
    # Prepare the filename
    output_filename = f"{output_directory}{cache_sz}_{nbanks}.csv"
    
    # Save the relevant data into the CSV file
    filtered_data[['Total area method3 (mm^2)', 'TSV BW(Byte/s)']].to_csv(output_filename, index=False)

print(f"Data files generated.")

