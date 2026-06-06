import numpy as np
import matplotlib.pyplot as plt

# 示例数据：y 和 x 大致呈二次函数关系
x = np.array([2, 5, 10, 17, 26]) # area
y = np.array([1, 2, 3, 4, 5])  # BW x = y^2 +1
fitted_y = []

# # 使用 numpy.polyfit 进行二次多项式拟合
# coeffs = np.polyfit(y, x, 2)  # coeffs 返回 [1, 0, 1]，分别对应二次项、一项和常数项

# # 输出拟合的系数
# print(f"拟合结果: a={coeffs[0]}, b={coeffs[1]}, c={coeffs[2]}")

# # 解二次方程 ay^2+by+c=x, x>0
# if coeffs[0] == 0:
#     for xdata in [2, 5, 10, 17, 26]:
#         fitted_y.append((xdata-coeffs[2])/coeffs[1])
# else:
#     # 计算拟合的 x 值
#     for xdata in [2, 5, 10, 17, 26]:
#         delta = coeffs[1]**2 - 4 * coeffs[0] * (coeffs[2] - xdata)  # 用 ** 代替 ^，计算判别式
#         if delta < 0:  # 判别式小于0时无实数解
#             print(f"x={xdata} 时，数据无法拟合.")
#             continue
#         rst = (-coeffs[1] + np.sqrt(delta)) / (2 * coeffs[0])  # 使用 math.sqrt 计算平方根
#         fitted_y.append(rst)  # 使用 append() 来添加元素到列表


# 适用于x关于y呈二次形式数据的拟合
def fitting_bin(x, y, fitted_x):
    fitted_y = []
    coeffs = np.polyfit(y, x, 2)  # 拟合的系数 [a, b, c]
    a, b, c = coeffs

    # 解二次方程 ay^2+by+c=x, y>0
    if a == 0:
        for xdata in fitted_x:
            if b == 0:
                print(f"x={xdata} 时，数据无法拟合.")
                continue
            fitted_y.append((xdata - c) / b)
    else:
        # 计算拟合的 y 值
        for xdata in fitted_x:
            delta = b**2 - 4 * a * (c - xdata)  # 计算判别式
            if delta < 0:  # 判别式小于0时无实数解
                print(f"x={xdata} 时，数据无法拟合.")
                continue
            rst = (-b + np.sqrt(delta)) / (2 * a)  # 计算平方根
            fitted_y.append(rst)  # 添加拟合的 y 值到列表

    return fitted_y

fitted_y = fitting_bin(x, y, x)

# 输出拟合的 y 值
print(f"拟合的 y 值: {fitted_y}")
            
