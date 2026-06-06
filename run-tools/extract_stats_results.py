#!/usr/bin/env python3
"""
Extract selected summary fields from CACTI stats files.

Usage:
    python3 extract_stats_results.py <user_defined_dir> [--include-cache|-c]

This script scans `../my_output/<user_defined_dir>/` for files named
`3dd_<n>_stats.txt`, finds a line that starts with `@-` and contains a
comma-separated list of numeric values, extracts the fields described below,
and writes a CSV to `../sample_config_files/cfg_results_fixed_io_<date>.csv`.

Field order (CSV header):
cache_sz,num_r_subarray,num_r_rank,num_r_bank,num_c_bank,num_TSV_tot,
num_data_TSV_tot,TSV_area,DRAM cell area,local WL driver area,
subarray sense amp area,total area,area efficiency,TSV BW

Notes:
- The script supports two formats of the @- line (14 or 16+ values). If the
    line has an extra integer field (data_bits) between num_data_TSV_tot and
    TSV_area the script will handle that (common in some outputs).
- By default the CSV writes a leading `No` column (the index from the stats
    filename) and excludes the `cache_sz` value. Use the `--include-cache` (or
    `-c`) flag to also include the `cache_sz` value as a second column.
"""

import os
import sys
import re
import csv
import datetime
import argparse


def find_stats_files(stats_dir):
    pattern = re.compile(r"^3dd_(\d+)_stats\.txt$")
    files = []
    for fn in os.listdir(stats_dir):
        m = pattern.match(fn)
        if m:
            idx = int(m.group(1))
            files.append((idx, os.path.join(stats_dir, fn)))
    files.sort()
    return files


def extract_values_from_file(path):
    # Return list of numeric strings found after the first '@-' marker, or None
    with open(path, 'r', errors='replace') as f:
        for line in f:
            if '@-' in line:
                # take substring after '@-'
                after = line.split('@-', 1)[1].strip()
                # remove any trailing characters after the numeric csv (keep only until end of line)
                # split by comma
                parts = [p.strip() for p in after.split(',') if p.strip() != '']
                return parts
    return None


def map_fields(parts):
    # parts: list of strings (numbers). Support two main layouts:
    # - 14 values (as written by some builds of io.cc)
    # - 16 values (an extra integer inserted after num_data_TSV_tot, e.g. data_bits)
    n = len(parts)
    if n < 14:
        return None

    # base mapping for 14-value layout (0-based indices)
    if n == 14:
        mapping = {
            'cache_sz (Gb)': parts[0],
            'num_r_subarray': parts[1],
            'num_r_rank': parts[2],
            'num_r_bank': parts[3],
            'num_c_bank': parts[4],
            'num_TSV_tot': parts[5],
            'num_data_TSV_tot': parts[6],
            'TSV_area': parts[7],
            'DRAM cell area': parts[8],
            'local WL driver area': parts[9],
            'subarray sense amp area': parts[10],
            'Total area (mm^2)': parts[11],
            'area efficiency': parts[12],
            'TSV BW (Byte/s)': parts[13],
        }
        return mapping

    # if there are extra fields (common case: 16 values), assume an extra
    # integer at index 7 (data_bits) and shift the area-related indices by +1
    if n >= 16:
        mapping = {
            'cache_sz (Gb)': parts[0],
            'num_r_subarray': parts[1],
            'num_r_rank': parts[2],
            'num_r_bank': parts[3],
            'num_c_bank': parts[4],
            'num_TSV_tot': parts[5],
            'num_data_TSV_tot': parts[6],
            # parts[7] is an extra value (e.g. data_bits) -> skip
            'TSV_area': parts[8],
            'DRAM cell area': parts[9],
            'local WL driver area': parts[10],
            'subarray sense amp area': parts[11],
            # choose total area from index 13 if present (as observed in examples)
            'Total area (mm^2)': parts[13] if n > 13 else parts[12],
            'area efficiency': parts[14] if n > 14 else parts[12],
            'TSV BW (Byte/s)': parts[15] if n > 15 else parts[-1],
        }
        return mapping

    # fallback: try to assign first 14 values
    mapping = {
        'cache_sz (Gb)': parts[0],
        'num_r_subarray': parts[1],
        'num_r_rank': parts[2],
        'num_r_bank': parts[3],
        'num_c_bank': parts[4],
        'num_TSV_tot': parts[5],
        'num_data_TSV_tot': parts[6],
        'TSV_area': parts[7],
        'DRAM cell area': parts[8],
        'local WL driver area': parts[9],
        'subarray sense amp area': parts[10],
        'Total area (mm^2)': parts[11],
        'area efficiency': parts[12],
        'TSV BW (Byte/s)': parts[13],
    }
    return mapping


def main():
    p = argparse.ArgumentParser(
        description="Extract selected summary fields from CACTI stats files.")
    p.add_argument('user_dir', help='subdirectory under ../my_output to scan')
    p.add_argument('-c', '--include-cache', dest='include_cache', action='store_true',
                   help='also include cache_sz as a CSV column (default: false)')
    args = p.parse_args()

    user_dir = args.user_dir
    include_cache = bool(args.include_cache)
    stats_dir = os.path.abspath(os.path.join('..', 'my_output', user_dir))
    if not os.path.isdir(stats_dir):
        print(f"Stats directory does not exist: {stats_dir}")
        sys.exit(1)

    files = find_stats_files(stats_dir)
    if not files:
        print(f"No stats files found in {stats_dir}")
        sys.exit(0)

    rows = []
    # core fields (exclude cache_sz). We will optionally prepend cache_sz
    # to the per-row keys when the flag is set.
    core_keys = ['num_r_subarray', 'num_r_rank', 'num_r_bank', 'num_c_bank',
                 'num_TSV_tot', 'num_data_TSV_tot', 'TSV_area', 'DRAM cell area',
                 'local WL driver area', 'subarray sense amp area', 'Total area (mm^2)',
                 'area efficiency', 'TSV BW (Byte/s)']

    # If requested, try to load parameter CSV to obtain size, UCA bank count and IO width
    param_map = {}  # idx -> (size_gb, uca_bank_count, io_width)
    param_column_labels = ['-size (Gb)', '-UCA bank count', '-IO width']
    if include_cache:
        # locate params file in ../sample_config_files
        sample_dir = os.path.abspath(os.path.join('..', 'sample_config_files'))
        today = datetime.date.today()
        date_str = f"{today.year}-{today.month}-{today.day}"
        param_filename = f'cfg_parameters_fixed_io_{date_str}.csv'
        param_path = os.path.join(sample_dir, param_filename)
        if not os.path.isfile(param_path):
            # fallback: pick the newest matching file in the directory
            try:
                candidates = [f for f in os.listdir(sample_dir) if f.startswith('cfg_parameters_fixed_io_') and f.endswith('.csv')]
                candidates.sort()
                if candidates:
                    param_path = os.path.join(sample_dir, candidates[-1])
                else:
                    param_path = None
            except FileNotFoundError:
                param_path = None

        if param_path and os.path.isfile(param_path):
            try:
                with open(param_path, 'r', newline='') as pf:
                    reader = csv.reader(pf)
                    hdr = next(reader, None)
                    if hdr is None:
                        print(f"Warning: parameter file {param_path} is empty")
                    else:
                        # normalize header strings
                        hdr_clean = [h.strip() for h in hdr]
                        # heuristics to find columns
                        # find No column (index for case number)
                        try:
                            no_idx = next(i for i,h in enumerate(hdr_clean) if h.lower().startswith('no'))
                        except StopIteration:
                            no_idx = 0
                        # size column: look for 'size' and 'gb'
                        size_idx = None
                        uca_idx = None
                        io_idx = None
                        for i,h in enumerate(hdr_clean):
                            hl = h.lower()
                            if 'size' in hl and 'gb' in hl:
                                size_idx = i
                            if 'uca' in hl and 'bank' in hl:
                                uca_idx = i
                            if 'io' in hl and 'width' in hl:
                                io_idx = i
                        # fallback heuristics
                        if size_idx is None and len(hdr_clean) > 1:
                            size_idx = 1
                        if uca_idx is None and len(hdr_clean) > 3:
                            uca_idx = 3
                        if io_idx is None and len(hdr_clean) > 4:
                            io_idx = 4

                        for row in reader:
                            if not row:
                                continue
                            try:
                                case_no = int(row[no_idx])
                            except Exception:
                                continue
                            size_val = row[size_idx].strip() if size_idx is not None and size_idx < len(row) else ''
                            uca_val = row[uca_idx].strip() if uca_idx is not None and uca_idx < len(row) else ''
                            io_val = row[io_idx].strip() if io_idx is not None and io_idx < len(row) else ''
                            param_map[case_no] = (size_val, uca_val, io_val)
            except Exception as e:
                print(f"Warning: failed to read parameter file {param_path}: {e}")
        else:
            print("Warning: no parameter file found in sample_config_files; cache columns will be empty")
    for idx, path in files:
        parts = extract_values_from_file(path)
        if parts is None:
            # no @- line: write No and empty fields
            if include_cache:
                rows.append((idx, [''] * 3 + [''] * len(core_keys)))
            else:
                rows.append((idx, [''] * len(core_keys)))
            continue
        mapping = map_fields(parts)
        if mapping is None:
            # unexpected format: write No and empty fields
            print(f"Warning: unexpected @- format in {path}, writing empty row")
            if include_cache:
                rows.append((idx, [''] * 3 + [''] * len(core_keys)))
            else:
                rows.append((idx, [''] * len(core_keys)))
            continue
        # build stats portion of the row
        stats_row = [mapping.get(k, '') for k in core_keys]
        if include_cache:
            param_vals = param_map.get(idx, ('', '', ''))
            row = list(param_vals) + stats_row
        else:
            row = stats_row
        rows.append((idx, row))

    # sort by case number and write CSV
    rows.sort(key=lambda x: x[0])
    today = datetime.date.today()
    date_str = f"{today.year}-{today.month}-{today.day}"
    out_dir = os.path.abspath(os.path.join('..', 'sample_config_files'))
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, f'cfg_results_fixed_io_{date_str}.csv')
    # final CSV header: No then the human-readable labels. If cache is
    # requested include it right after No.
    if include_cache:
        csv_header = ['No'] + param_column_labels + core_keys
    else:
        csv_header = ['No'] + core_keys
    with open(out_path, 'w', newline='') as csvf:
        writer = csv.writer(csvf)
        writer.writerow(csv_header)
        for idx, row in rows:
            writer.writerow([idx] + row)

    print(f"Wrote {len(rows)} result rows to {out_path}")


if __name__ == '__main__':
    main()
