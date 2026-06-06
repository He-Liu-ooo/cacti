

"""
Preprocess CACTI results for plotting/analysis.

This script reads a consolidated CACTI results CSV (produced by
`extract_stats_results.py`), filters rows by area, and emits smaller CSV
files grouped by (cache size, UCA bank count, IO width) into the
`../sample_config_files/intermediate_data/fixed_io/` directory.

Behavior:
- Loads the consolidated results CSV specified by `cfg_results_file_path`.
- Drops rows missing required columns.
- For each unique (-size (Gb), -UCA bank count, -IO width) combination,
  filters rows with `Total area (mm^2)` <= max_area and writes a CSV with
  two columns: `Total area (mm^2)` and `TSV BW (Byte/s)`.

Adjust the `cfg_results_file_path`, `output_directory`, and `max_area`
variables near the top of the file if you need different inputs or
output locations.

Example:
    python3 preprocess_stats_results.py  # (this script is simple; run it)
"""

import pandas as pd
import os

cfg_results_file_path = f'../sample_config_files/cfg_results_fixed_io_2025-11-1.csv'
output_directory = f'../sample_config_files/intermediate_data/fixed_io/'

max_area = 400  # maximum area

data = pd.read_csv(cfg_results_file_path)

# Ensure there are no invalid rows or missing values
data = data.dropna(subset=['-size (Gb)', '-IO width', 'Total area (mm^2)', 'TSV BW (Byte/s)'])

# Create the directory if it doesn't exist
os.makedirs(output_directory, exist_ok=True)

for cache_sz, io_width in data[['-size (Gb)', '-IO width']].drop_duplicates().values:
    # Filter data for the current combination of cache_sz and nbanks
    filtered_data = data[(data['-size (Gb)'] == cache_sz) & (data['-IO width'] == io_width)]

    filtered_data = filtered_data[filtered_data['Total area (mm^2)'] <= max_area]

    # If there is no valid data after the area filter, skip the current iteration
    if filtered_data.empty:
        continue
    
    # Prepare the filename
    output_filename = f"{output_directory}{int(cache_sz)}_{int(io_width)}.csv"

    # Save the relevant data into the CSV file
    filtered_data[['Total area (mm^2)', 'TSV BW (Byte/s)']].to_csv(output_filename, index=False)

print(f"Data files generated.")

