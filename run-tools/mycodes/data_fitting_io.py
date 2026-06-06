import pandas as pd
import numpy as np
import os
import csv

# 输入/输出目录
proj_name = "all-iofixed"
input_directory = f'../my_output/data/{proj_name}/'
output_directory = '../my_output/fitting'
output_filename = f"{proj_name}.csv"

target_areas = [70, 105, 122.5, 210, 227.5, 245, 280, 315, 350] 

os.makedirs(output_directory, exist_ok=True)

# 适用于二次形式数据的拟合函数
def fitting_bin(x, y, fitted_x):
    fitted_y = []
    coeffs = np.polyfit(y, x, 2)  # 拟合的系数 [a, b, c]
    a, b, c = coeffs

    # 解二次方程 ay^2+by+c=x, y>0
    if a == 0:
        if b == 0:
            print(f"    x={xdata} 时，为平行线，数据无法拟合.")
            for xdata in fitted_x:                
                fitted_y.append("")
                continue
        else:
            fitted_y.append((xdata - c) / b)
    else:
        for xdata in fitted_x:
            delta = b**2 - 4 * a * (c - xdata)  # 计算判别式
            if delta < 0:  # 判别式小于0时无实数解
                print(f"    x={xdata} 时，无实数解，数据无法拟合.")
                fitted_y.append("")
                continue
            rst = (-b + np.sqrt(delta)) / (2 * a)  # 计算平方根
            fitted_y.append(rst)  # 添加拟合的 y 值到列表
    if not len(fitted_y) == len(fitted_x):
        print(f"    拟合数据数量不匹配.")
        print(f"    {fitted_y}")
    return fitted_y

# 打开输出文件，准备写入所有数据
output_path = os.path.join(output_directory, output_filename)

with open(output_path, 'w', newline='') as f:
    writer = csv.writer(f)

    # 写入标题行
    columns = []
    for i in range(len(target_areas)):
        columns.append(f"Cache Size {i+1}")  # 偶数列: Cache Size
        columns.append(f"Fitted BW {i+1}")   # 奇数列: Fitted BW
    writer.writerow(columns)

    # 遍历每个文件
    for filename in os.listdir(input_directory):
        print(f"---begin {filename} ---")
        if not filename.endswith('.csv'):
            continue  

        file_path = os.path.join(input_directory, filename)

        # 解析文件名获得cache_size
        cache_size, burst_depth, io_width = filename.replace('.csv', '').split('_')

        # 读取 CSV 数据
        try:
            df = pd.read_csv(file_path)
        except Exception as e:
            print(f"Skipping {filename} due to read error: {e}")
            continue

        area = df['Total area method3 (mm^2)'].values
        bw = df['TSV BW(Byte/s)'].values

        # 如果数据点太少，跳过
        if len(area) < 2:
            print(f"跳过 {filename} ，由于数据点太少")
            continue

        # 获取原数据的最大和最小 area
        area_min, area_max = np.min(area), np.max(area)

        # 如果拟合area均不在范围内，跳过
        if all(a < area_min or a > area_max for a in target_areas):
            print(f"跳过 {filename} 由于拟合超出范围.")
            continue

        # 使用 fitting_bin 函数进行二次形式拟合 bw-area
        fitted_bw = fitting_bin(area, bw, target_areas)

        # 只保留符合范围内的 area 数据
        filtered_area_dict = [i for i in range(len(target_areas)) if area_min <= target_areas[i] <= area_max]

        # 填充数据
        data = []
        for i in range(len(target_areas)):
            if i in filtered_area_dict and fitted_bw[i] != "" and fitted_bw[i] >= 0:
                data.append(cache_size)  # 偶数列: Cache Size
                data.append(fitted_bw[i])  # 奇数列: Fitted BW
            else:
                # 对于不在范围内的部分，填入空元素
                data.append("")  # 空的 Cache Size 列
                data.append("")  # 空的 Fitted BW 列


        # 写入该文件的所有数据
        writer.writerow(data)

print("All fitting results generated.")
