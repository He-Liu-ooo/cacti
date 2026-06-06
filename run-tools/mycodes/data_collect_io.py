# This file can collect data from output.csv. (是那个有cache size和nbanks的大表)
# Grap [cache size] and [nbanks], put all legal data into [user def]_[cachesize]_[nbanks].csv
# All .csv are in ../myoutput/matlab/data

import pandas as pd
import os

proj_name = "all-iofixed"
file_path = f'../input/{proj_name}.csv'
output_directory = f'../my_output/data/{proj_name}/'

max_area = 500  # maximum area

data = pd.read_csv(file_path)

# Ensure there are no invalid rows or missing values
data = data.dropna(subset=['cache_sz (Gb)', 'burst_depth','io_width', 'Total area method3 (mm^2)', 'TSV BW(Byte/s)'])

# Create the directory if it doesn't exist
os.makedirs(output_directory, exist_ok=True)

for cache_sz, burst_depth, io_width in data[['cache_sz (Gb)', 'burst_depth','io_width']].drop_duplicates().values:
    # Filter data for the current combination of cache_sz and nbanks
    filtered_data = data[(data['cache_sz (Gb)'] == cache_sz) & (data['burst_depth'] == burst_depth)& (data['io_width'] == io_width)]
    
    filtered_data = filtered_data[filtered_data['Total area method3 (mm^2)'] <= max_area]
    
    # If there is no valid data after the area filter, skip the current iteration
    if filtered_data.empty:
        continue
    
    # Prepare the filename
    output_filename = f"{output_directory}{cache_sz}_{burst_depth}_{io_width}.csv"
    
    # Save the relevant data into the CSV file
    filtered_data[['Total area method3 (mm^2)', 'TSV BW(Byte/s)']].to_csv(output_filename, index=False)

print(f"Data files generated.")

