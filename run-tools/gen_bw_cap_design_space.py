#!/usr/bin/env python3
"""
Generate bandwidth-capacity design space CSV.

This script reads `bandwidth_capacity_dict`, `area_ratio_dict`, and
`nvm_density` from `excel_memory_design_space.py` (must be in the same
directory), enumerates combinations and writes a CSV to
`../sample_config_files/bw_cap_design_space_{date}.csv` where {date} is
the current year-month-day.

CSV header:
No, dram_capacity (GB), dram_capacity (Byte), dram_hw_bandwidth (Byte/s),
nvm_capacity (GB), nvm_capacity (Byte), nvm_hw_bandwidth (Byte/s)

Loop order: for each key in `area_ratio_dict`, for each (dram_key, dram_val)
in `bandwidth_capacity_dict` (outer), and for each (nvm_key, nvm_val)
in `bandwidth_capacity_dict` (inner). The formulas follow the user's
specification in the workspace notes.
"""

import os
import csv
import datetime

# The script uses the local dictionaries defined below. The project no
# longer includes `excel_memory_design_space.py`, so we don't attempt to
# import it; the constants below are authoritative.

bandwidth_capacity_dict = {
    4: 138000000000,
    8: 112000000000,
    16: 59000000000
}

# multiplier for NVM density relative to DRAM (provided by user)
nvm_density = 4

area_ratio_dict = {
    2: 18,
    4: 16,
    8: 12,
    10: 10,
    12: 8,
    16: 4,
    18: 2
}

# Local constants are used directly below.

def main():
    today = datetime.date.today()
    date_str = f"{today.year}-{today.month}-{today.day}"

    out_dir = os.path.abspath(os.path.join('..', 'sample_config_files'))
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, f'bw_cap_design_space_{date_str}.csv')

    header = ['No', 'dram_capacity (GB)', 'dram_capacity (Byte)',
              'dram_hw_bandwidth (Byte/s)', 'nvm_capacity (GB)',
              'nvm_capacity (Byte)', 'nvm_hw_bandwidth (Byte/s)']

    no = 1
    with open(out_path, 'w', newline='') as csvf:
        writer = csv.writer(csvf)
        writer.writerow(header)

        # iterate area_ratio_dict keys then dram and nvm bandwidth dicts
        for ar_key in area_ratio_dict.keys():
            for dram_k, dram_v in bandwidth_capacity_dict.items():
                for nvm_k, nvm_v in bandwidth_capacity_dict.items():
                    # dram calculations (use dram_k and dram_v)
                    dram_capacity_gb = (dram_k * ar_key) / 8.0
                    dram_capacity_bytes = int(dram_capacity_gb * (1024 ** 3))
                    dram_hw_bandwidth = int(dram_v * ar_key)

                    # nvm calculations (use nvm_k and nvm_v)
                    nvm_capacity_gb = (nvm_k * area_ratio_dict[ar_key] * nvm_density) / 8.0
                    nvm_capacity_bytes = int(nvm_capacity_gb * (1024 ** 3))
                    nvm_hw_bandwidth = int(nvm_v * area_ratio_dict[ar_key])

                    writer.writerow([
                        no,
                        f"{dram_capacity_gb}",
                        dram_capacity_bytes,
                        dram_hw_bandwidth,
                        f"{nvm_capacity_gb}",
                        nvm_capacity_bytes,
                        nvm_hw_bandwidth,
                    ])
                    no += 1

    print(f"Wrote {no-1} rows to {out_path}")

if __name__ == '__main__':
    main()
