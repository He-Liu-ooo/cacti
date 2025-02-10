#!/usr/bin/python3

"""
This script travserse all configs in ../sample_config_files/config_traverse.csv
and creates corresponding csv files under user-defined-subdir under ../sample_config_files/
"""

import os, sys
import csv
import re

cfg_files_dir_root = "../sample_config_files/"

def generate(user_defined_dir):
    updated_cfg_files_dir_root = cfg_files_dir_root + user_defined_dir
    updated_cfg_files_dir_root = os.path.abspath(updated_cfg_files_dir_root)
    
    example_cfg_dir = "../sample_config_files/3dd_example.cfg"
    csv_dir = "../sample_config_files/config_traverse-2024-10-29-fixed-nbanks.csv"
    example_cfg_dir = os.path.abspath(example_cfg_dir)
    csv_dir = os.path.abspath(csv_dir)
    
    with open(example_cfg_dir) as example_cfg_file:
        example_cfg_lines = example_cfg_file.readlines()
        
    with open(csv_dir) as csv_file:
        csv_lines = csv_file.readlines()
        first_csv_line_list = csv_lines[0].split(',')
        first_csv_line_list[-1] = first_csv_line_list[-1].replace('\n', '')
        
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
                        
if __name__ == "__main__":
    if sys.argv[1] == '-h' or len(sys.argv) != 2:
        print("usage: python3 gen_cfg_files.py cacti-3dd-2024-10-26")
    else:
        generate(sys.argv[1])