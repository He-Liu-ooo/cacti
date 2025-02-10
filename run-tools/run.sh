#!/bin/bash

# ================ Generate cfg files based on the traverse configs =================== #
python3 gen_cfg_files.py cacti-3dd-2024-10-29

# ========================== Start multiple calculations ============================== #
python3 run_cfgs.py cacti-3dd-2024-10-25
# usage: python3 run_cfgs.py user-defined-dir

# =========================== Collect stats data & plot =============================== #
python3 output_csv.py cacti-3dd-2024-10-25
# usage: python3 plot_stats.py user-defined-dir