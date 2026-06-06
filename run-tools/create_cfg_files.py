#!/usr/bin/python3

"""
Generate .cfg files from a CSV of parameter combinations.

Behavior:
- Read a CSV file (currently configured via `csv_dir`) that lists configuration
    values per row. The first CSV row is expected to be a header whose columns
    correspond to configuration keys present in the example .cfg template.
- For each data row in the CSV, create a new .cfg file under a user-specified
    subdirectory of `../sample_config_files/` (the subdirectory name is provided
    as the script argument). The output file name is `3dd_<row_index>.cfg`.
- The script uses an example template (`example_cfg_dir`) and replaces numeric
    values in lines that contain header keys with the corresponding CSV values.

Usage:
        python3 create_cfg_files.py <output-subdir>

Example:
        python3 create_cfg_files.py fixed-io-2025-11-1

Notes:
- The current CSV and template paths are hardcoded in the script; you can
    modify `csv_dir` and `example_cfg_dir` variables to point to different files.
"""

import os, sys
import csv
import re

cfg_files_dir_root = "../sample_config_files/"

def generate(user_defined_dir):
    updated_cfg_files_dir_root = cfg_files_dir_root + user_defined_dir
    updated_cfg_files_dir_root = os.path.abspath(updated_cfg_files_dir_root)
    # Ensure the target directory exists so we can write generated cfg files
    os.makedirs(updated_cfg_files_dir_root, exist_ok=True)
    
    example_cfg_dir = "../sample_config_files/3dd_example-fixed-io.cfg" # here to change cfg file 
    csv_dir = "../sample_config_files/cfg_parameters_fixed_io_2025-11-1.csv" #here to change test data
    example_cfg_dir = os.path.abspath(example_cfg_dir)
    csv_dir = os.path.abspath(csv_dir)
    
    with open(example_cfg_dir) as example_cfg_file:
        example_cfg_lines = example_cfg_file.readlines()
        
    with open(csv_dir) as csv_file:
        csv_lines = csv_file.readlines()
        first_csv_line_list = csv_lines[0].split(',')
        first_csv_line_list[-1] = first_csv_line_list[-1].replace('\n', '')
        
        generated_count = 0
        for csv_line in csv_lines[1:]:
            csv_line_list = csv_line.split(',')
            case_no = csv_line_list[0]
            updated_cfg_files_dir = updated_cfg_files_dir_root + '/3dd_' + case_no + '.cfg'
            new_cfg_lines = example_cfg_lines.copy()
            
            cfg_no = 0
            for config in first_csv_line_list[1:]:
                cfg_line_no = 0
                for cfg_line in new_cfg_lines:
                    if config in cfg_line:
                        cfg_no = cfg_no + 1
                        new_cfg_lines[cfg_line_no] = re.sub(r'\d+$', str(csv_line_list[cfg_no]), cfg_line)
                        break
                    cfg_line_no = cfg_line_no + 1
                    
            with open(updated_cfg_files_dir, 'w') as new_file:
                new_file.writelines(new_cfg_lines)
            generated_count += 1
    
    print(f"Generated {generated_count} cfg files in {updated_cfg_files_dir_root}")
                        
if __name__ == "__main__":
    if sys.argv[1] == '-h' or len(sys.argv) != 2:
        print("usage: python3 create_cfg_files.py fixed-io-2025-11-1")
    else:
        generate(sys.argv[1])