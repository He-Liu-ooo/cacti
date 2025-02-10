#!/usr/bin/python3

""" 
This file reads output.csv and break it down to matlab-readable .csv file for plotting.
Generated file example:
area_cache_sz_1,1,2,3,4,5
bw_cache_sz_1,1,2,3,4,5
area_cache_sz_2,1,2,3,4,5
bw_cache_sz_2,1,2,3,4,5
...
"""

import sys, os
import math
import csv

output_csv_file_root = "../my_output/"
output_matlab_csv_file = "./matlab.csv"
capacity_num = 9
max_area = 175.54
area_list = [[] for _ in range(capacity_num)]
bw_list = [[] for _ in range(capacity_num)]

def generate(user_defined_dir):

    updated_output_csv_file = output_csv_file_root + user_defined_dir + '/output.csv'
    updated_output_csv_file = os.path.abspath(updated_output_csv_file)
    
    updated_output_matlab_csv_file = os.path.abspath(output_matlab_csv_file)
    
    with open(updated_output_csv_file) as org_csv_file:
      org_csv_lines = org_csv_file.readlines()
    
    for org_csv_line in org_csv_lines:
        if "INVALID" in org_csv_line:
            continue
        org_csv_line_list = org_csv_line.split(',')
        capacity = int(org_csv_line_list[1])
        if float(org_csv_line_list[13]) > max_area:
            continue
        area_list[int(math.log(capacity, 2))].append(org_csv_line_list[13])
        bw_list[int(math.log(capacity, 2))].append(int(float(org_csv_line_list[-1].replace('\n', ''))))
    
    with open(updated_output_matlab_csv_file, 'w') as matlab_csv_file:
        csv_writer = csv.writer(matlab_csv_file)
        
        for i in range(capacity_num):
            csv_writer.writerow(area_list[i])
            csv_writer.writerow(bw_list[i])

if __name__ == "__main__":
    if sys.argv[1] == '-h' or len(sys.argv) != 2:
        print("usage: python3 gen_matlab_csv.py cacti-3dd-2024-10-26")
    else:
        generate(sys.argv[1])