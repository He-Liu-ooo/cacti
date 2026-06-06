import itertools
import pandas as pd

output_file = '../sample_config_files/test_8G.csv'
combinations = []

# Define the lists for the columns
# 1
size_gb = [8]
uca_bank_count = [4]
burst_depth = [32, 64, 128]
io_width = list(range(4, 33))

tst_combinations = list(itertools.product(size_gb, uca_bank_count, burst_depth, io_width))
combinations += tst_combinations

# 2
size_gb = [8]
uca_bank_count = [8]
burst_depth = [16, 32, 64, 128]
io_width = list(range(2, 17))

tst_combinations = list(itertools.product(size_gb, uca_bank_count, burst_depth, io_width))
combinations += tst_combinations

# 3
size_gb = [8]
uca_bank_count = [16]
burst_depth = [16, 32, 64, 128]
io_width = list(range(1, 17))

tst_combinations = list(itertools.product(size_gb, uca_bank_count, burst_depth, io_width))
combinations += tst_combinations

# 4
size_gb = [8]
uca_bank_count = [32]
burst_depth = [8, 16, 32, 64, 128]
io_width = list(range(1, 9))

tst_combinations = list(itertools.product(size_gb, uca_bank_count, burst_depth, io_width))
combinations += tst_combinations

# 5
size_gb = [8]
uca_bank_count = [64]
burst_depth = [8, 16, 32, 64]
io_width = list(range(1, 9))

tst_combinations = list(itertools.product(size_gb, uca_bank_count, burst_depth, io_width))
combinations += tst_combinations

# 6
size_gb = [8]
uca_bank_count = [128]
burst_depth = [4, 8, 16, 32]
io_width = list(range(1, 5))

tst_combinations = list(itertools.product(size_gb, uca_bank_count, burst_depth, io_width))
combinations += tst_combinations

# 7
size_gb = [8]
uca_bank_count = [256]
burst_depth = [4, 8, 16]
io_width = list(range(1, 5))

tst_combinations = list(itertools.product(size_gb, uca_bank_count, burst_depth, io_width))
combinations += tst_combinations

# 8
size_gb = [8]
uca_bank_count = [512]
burst_depth = [2, 4, 8]
io_width = list(range(1, 3))

tst_combinations = list(itertools.product(size_gb, uca_bank_count, burst_depth, io_width))
combinations += tst_combinations

# 9
size_gb = [8]
uca_bank_count = [1024]
burst_depth = [2, 4]
io_width = list(range(1, 3))

tst_combinations = list(itertools.product(size_gb, uca_bank_count, burst_depth, io_width))
combinations += tst_combinations

# Now, compute the page size as 256 * burst_depth * io_width for each combination
data = []
for combo in combinations:
    size, uca, burst, io = combo
    if burst >= io:
        page_size = 256 * burst * io  # Calculate the page size
        data.append((size, page_size, uca, burst, io))

# Create a DataFrame from the calculated data
df = pd.DataFrame(data, columns=["size (Gb)", "page size (bits)", "UCA bank count", "burst depth", "IO width"])

df.to_csv(f'{output_file}', index=True)

# Show the first few rows of the DataFrame
df.head()