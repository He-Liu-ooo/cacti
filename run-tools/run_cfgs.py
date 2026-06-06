#!/usr/bin/python3

""" 
This script runs all cfg files under ../sample_config_files/user-defined-dir.
cfg files under ../sample_config_files/user-defined-dir have name format: 3dd_[no].cfg
"""

import os, sys
from multiprocessing import Pool

cfg_dir_root = "../sample_config_files/"

proc_num = 30 # total proc numbers in Pool

def sim_mission(cmd):
    print(f"\033[35msim_mission:\033[0m {cmd}")
    os.system(cmd)
                                  
def exe_sims(user_defined_dir):
    
    # Ensure output directory for cacti exists: ../my_output/<user_defined_dir>/
    output_dir_root = os.path.join("..", "my_output", user_defined_dir, "")
    os.makedirs(output_dir_root, exist_ok=True)

    pool = Pool(proc_num)

    updated_cfg_dir_root = cfg_dir_root + user_defined_dir + "/"
    cfg_file_names = [f for f in os.listdir(updated_cfg_dir_root) if os.path.isfile(os.path.join(updated_cfg_dir_root, f))]
    cfg_file_names.sort()
    
    for cfg_file_name in cfg_file_names:

        updated_cfg_dir = updated_cfg_dir_root + cfg_file_name
        updated_cfg_dir = os.path.abspath(updated_cfg_dir)
        print(f"\033[34mRead cfg file:\033[0m {updated_cfg_dir}")
            
        cmd = f"../cacti -infile {updated_cfg_dir}"
        pool.apply_async(sim_mission, args=(cmd,))
        
    pool.close()
    pool.join()
    
if __name__ == "__main__":
    if (sys.argv[0] == '-h') or (len(sys.argv) != 2):
        print("usage: python3 run_cfgs.py user-defined-dir")
    else:
        exe_sims(sys.argv[1])