# This file can draw area - BW scatter plot using .csv
# Generate [user def]_[cachesize]_[nbanks].png for each [user def]_[cachesize]_[nbanks].csv
# All .png are in ./myplots

import pandas as pd
import os
import matplotlib.pyplot as plt

# 输入/输出目录
input_directory = '../myoutput/'
output_directory = './myplots/'

# 创建保存图片的目录
os.makedirs(output_directory, exist_ok=True)

# 遍历所有CSV文件
for filename in os.listdir(input_directory):
    if filename.endswith('.csv'):
        file_path = os.path.join(input_directory, filename)
        
        # 解析文件名
        try:
            cache_size, nbanks = filename.replace('.csv', '').split('_')
        except ValueError:
            print(f"Skipping invalid filename: {filename}")
            continue
        
        # 读取CSV数据
        df = pd.read_csv(file_path)
        
        if 'Total area method3 (mm^2)' not in df.columns or 'TSV BW(Byte/s)' not in df.columns:
            print(f"Skipping {filename} due to missing columns.")
            continue

        area = df['Total area method3 (mm^2)']
        bw = df['TSV BW(Byte/s)']
        
        # 绘制散点图
        plt.figure(figsize=(8, 6))
        plt.scatter(area, bw, alpha=0.7)
        plt.xlabel('Total Area (mm²)')
        plt.ylabel('TSV BW (Byte/s)')
        plt.title(f'Cache Size: {cache_size} GB, Nbanks: {nbanks}')
        plt.grid(True)

        # 保存图片
        output_file = os.path.join(output_directory, f"{cache_size}_{nbanks}.png")
        plt.savefig(output_file)
        plt.close()
        
        print(f"Generated plot: {output_file}")

print("All plots generated.")
