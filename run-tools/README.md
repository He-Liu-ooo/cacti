# README
+ `gen_cfg_files.py`
  + This script travserses all configs under `../sample_config_files/config_traverse-xxx.csv` (determined by variable `csv_dir` in function `generate()`) and creates corresponding csv files (based on `../sample_config_files/3dd_example.cfg`) under [user-defined-subdir] under `../sample_config_files/`. [user-defined-subdir] is the input of this script.
+ `run_cfgs.py`
  + This script runs all cfg files under `../sample_config_files/user-defined-subdir`, all output will be created under `../my_output/user-defined-subdir`. cfg files under `../sample_config_files/user-defined-dir` have name format: `3dd_[no].cfg`. [user-defined-subdir] is the input of this script.
+ `output_csv.py`
  + This script travserses all stats files under `../my_output/user-defined-dir/` and creates `output.csv` under the same directory. 
  + The meaning of each column (expect the first column, which is the case number) in `output.csv` is according to the output lines in `io.cc`:
    ```
    file << "@-" << g_ip->cache_sz << "," << fr->data_array2->num_row_subarray << "," << fr->data_array2->num_col_subarray << "," << fr->data_array2->num_row_subarray * fr->data_array2->Ndbl << "," <<
              fr->data_array2->num_col_subarray * fr->data_array2->Ndbl << "," << fr->data_array2->num_TSV_tot << "," << fr->data_array2->num_data_TSV_tot << "," << 
              g_ip->nbanks * g_ip->burst_depth * g_ip->io_width << "," << fr->data_array2->area_TSV_tot /1e6 << "," <<
              fr->data_array2->area_ram_cells/1e6 << "," << fr->data_array2->area_lwl_drv/1e6 << "," << fr->data_array2->area_sense_amp/1e6 << "," << fr->data_array2->area/1e6 << "," << 
                                                                                                fr->data_array2->area_ram_cells/1e6 + fr->data_array2->area_lwl_drv/1e6 + 
                                                                                                fr->data_array2->area_sense_amp/1e6 + fr->data_array2->area_row_predec_dec/1e6 + 
                                                                                                fr->data_array2->area_col_predec_dec/1e6 + fr->data_array2->area_bus/1e6 + 
                                                                                                fr->data_array2->area_address_bus/1e6 + fr->data_array2->area_data_bus/1e6 + 
                                                                                                fr->data_array2->area_data_drv/1e6 + fr->data_array2->area_IOSA/1e6 + 
                                                                                                fr->data_array2->area_TSV_tot /1e6 << "," << fr->data_array2->area_efficiency << "," <<
              fr->data_array2->num_data_TSV_tot * 0.5 * 667000000 / 8 << endl;
    ```
+ `gen_matlab_csv.py`
  + This file reads `output.csv` of user-defined-subdir (script input) and break it down to matlab-readable `matlab.csv` file under `run-tool/` for plotting.
  + Generated file example:
    ```
    area_cache_sz_1,1,2,3,4,5
    bw_cache_sz_1,1,2,3,4,5
    area_cache_sz_2,1,2,3,4,5
    bw_cache_sz_2,1,2,3,4,5
    ...
    ```