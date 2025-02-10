#!/usr/bin/python3

"""
This script travserse all stats files under ../my_output/user-defined-dir/
"""

import sys, os
import time
import re
import math
import matplotlib.pyplot as plt
import numpy as np

output_dir_root = "../my_output/"


def extract_combined_number_from_string(s):
    matches = re.findall(r'\d+', s)
    if matches:
        combined_number_str = ''.join(matches)
        return float(combined_number_str)
    else:
        raise ValueError("\033[31mno numeric values found in the string.\033[0m")

def traverse(user_defined_dir):
    
    """ count cfg points """
    updated_output_dir_root = output_dir_root + user_defined_dir
    updated_output_dir_root = os.path.abspath(updated_output_dir_root)
    updated_output_dir_root = updated_output_dir_root + '/'
    output_file_names = [f for f in os.listdir(updated_output_dir_root) if os.path.isfile(os.path.join(updated_output_dir_root, f))]
    output_file_names.sort()
    csv_file_dir = updated_output_dir_root + 'output.csv'
    
    for output_file_name in output_file_names:
        output_file_name_list = output_file_name.split('_')
        output_file_dir = updated_output_dir_root + output_file_name
        
        if 'stats' in output_file_name_list[-1]:
            case_no = output_file_name_list[1]
            # print(output_file_dir)
            with open(output_file_dir, 'r') as stats_file:
                lines = stats_file.readlines()

            with open(csv_file_dir, 'a') as csv_file:
                flag = False
                for line in lines:
                    if line.startswith('@'):
                        csv_file.write(case_no + ',' + line.split('-')[-1])
                        # print("find!")
                        flag = True
                        break
                if flag == False:
                    csv_file.write(case_no + ',INVALID\n')
                    
 
if __name__ == "__main__":
    if sys.argv[1] == '-h' or len(sys.argv) != 2:
        print("usage: python3 output_csv.py cacti-3dd-2024-10-25")
    else:
        traverse(sys.argv[1])