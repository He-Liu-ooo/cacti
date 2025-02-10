""" 
Read .csv files from ../data/ and 
plot figures about how RAM area breakdown & BW. vary with key micro-arch design params. to ../data/
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import time

# choice = 0    # nbanks
choice = 1    # page_sz_bits

if choice == 0:
  csv_file_path = '../data/page_sz_bits_32768_cap_32.csv'
  data_points_num = 10
else:
  csv_file_path = '../data/nbanks_16_cap_32.csv'
  data_points_num = 8

area_bandwidth_list = ['cell_area', 
                       'local_wl_drv_area', 
                       'sense_amplifier_area',
                       'other_periph_circuits_area',
                       'bandwidth']

area_colors = {
    'cell_area': 'gold',
    'local_wl_drv_area': 'paleturquoise',
    'sense_amplifier_area': 'darkturquoise',
    'other_periph_circuits_area': 'dodgerblue'
}

df = pd.read_csv(csv_file_path)
raw_data = df.to_numpy()
# print(raw_data)
x_label = raw_data[:, 0].astype(int)
x_list = np.arange(1, data_points_num + 1, 1)
# print(x_list)

fig = plt.figure(figsize=(24, 16))  
ax1 = fig.add_subplot(111)

# area breakdown
bottom = np.zeros(data_points_num)
for i in range(4):
    # print(raw_data[:, i+1])
    ax1.bar(x_list, raw_data[:, i+1], width=.5, bottom=bottom, color=area_colors[area_bandwidth_list[i]])
    bottom += raw_data[:, i+1]
if choice == 0:
  ax1.set_xlabel('nbanks', fontsize=20)
else:
  ax1.set_xlabel('page_sz_bits', fontsize=20)
ax1.set_ylabel('Area Breakdown (mm^2)', fontsize=20)

ax1.set_xticks(x_list)
ax1.set_xticklabels(x_label)
plt.xticks(rotation=45, fontsize=20)
plt.yticks(fontsize=20)

custom_legend = [plt.Line2D([0], [0], color=color, lw=4) for color in area_colors.values()]
legend_labels = list(area_colors.keys())
ax1.legend(custom_legend, legend_labels, bbox_to_anchor=(1.05, 1), loc='upper left', borderaxespad=0., prop={'size': 20})
plt.subplots_adjust(right=0.5)
# plt.legend(fontsize=15)

# for i in range(len(x_list)):
#     magnitude = math.floor(math.log10(y_lim_transaction))
#     ax.text(x_list[i], bottom[i], f'{round(bottom[i] / (10**magnitude), 3)}', ha='center', va='bottom', rotation=45, fontsize=15)

# bandwidth
ax2 = ax1.twinx()
ax2.plot(x_list, raw_data[:, -1], color='black', label='Line Graph', marker='x', markersize=15)
ax2.set_ylabel('Bandwidth (GB/s)', fontsize=20)
ax2.set_yscale('log')
ax2.tick_params(axis='y', labelsize=20)

if choice == 0:
  ax1.set_title('RAM Area Breakdown & Bandwidth with capacity=32GB, page_sz_bits=32768', fontsize=25)
  plt.savefig("../data/page_sz_bits_32768_cap_32" + "@" + time.strftime('%Y-%m-%d-%H:%M:%S', time.localtime()) + ".png", dpi=300)
else:
  ax1.set_title('RAM Area Breakdown & Bandwidth with capacity=32GB, nbanks=16', fontsize=25)
  plt.savefig("../data/nbanks_16_cap_32" + "@" + time.strftime('%Y-%m-%d-%H:%M:%S', time.localtime()) + ".png", dpi=300)