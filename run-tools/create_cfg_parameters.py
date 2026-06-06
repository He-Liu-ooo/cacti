#!/usr/bin/env python3
"""
Generate cfg_parameters_fixed_io.csv.

Summary:
- This script enumerates all configuration combinations defined by the
    candidate lists at the top of this file: `nbanks_candidates`,
    `cache_sz_candidates`, `io_width_candidates`, and the constants
    `page_sz_const` and `burst_depth`.
- Iteration order (outer -> inner): `io_width_candidates`,
    `cache_sz_candidates`, `nbanks_candidates`.
- The "-page size (bits)" column is computed as:
    `page_size_bits = burst_depth * io_width * page_sz_const`.
- The CSV is written to `sample_config_files/cfg_parameters_fixed_io.csv` in
    the repository root. The header is exactly:
    `No,-size (Gb),-page size (bits),-UCA bank count,-IO width`.
- Each output row is numeric; the first column is a zero-based index.

"""

import csv
import os
import datetime

nbanks_candidates = [1, 2, 4, 8, 16, 32, 64, 128]
cache_sz_candidates = [1, 2, 4, 8, 16, 32, 64, 128]
io_width_candidates = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096]
page_sz_const = 256
burst_depth = 64

# Load parameter module from this directory (works even if directory name has hyphen)
# Write output under the repository's sample_config_files directory
# Build output path under sample_config_files and append today's date to filename
# Place `sample_config_files` in the parent of the current execution directory
# (i.e., os.getcwd()'s parent). This matches the requirement that
# sample_config_files is "one level above the execution directory".
sample_dir = os.path.join(os.path.dirname(os.getcwd()), 'sample_config_files')
os.makedirs(sample_dir, exist_ok=True)
today = datetime.date.today()
date_str = f"{today.year}-{today.month}-{today.day}"
out_path = os.path.join(sample_dir, f'cfg_parameters_fixed_io_{date_str}.csv')

with open(out_path, 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    # Header exactly as requested
    writer.writerow(['No', '-size (Gb)', '-page size (bits)', '-UCA bank count', '-IO width'])

    idx = 0
    for io_width in io_width_candidates:               # outer loop
        for cache_sz in cache_sz_candidates:          # middle loop
            for nbanks in nbanks_candidates:          # inner loop
                page_size_bits = burst_depth * io_width * page_sz_const
                writer.writerow([idx, cache_sz, page_size_bits, nbanks, io_width])
                idx += 1

print(f'Wrote {idx} rows to {out_path}')
