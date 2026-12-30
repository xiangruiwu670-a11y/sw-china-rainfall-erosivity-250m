import os
import pandas as pd
import numpy as np

# 指定包含CSV文件的文件夹路径
input_folder = 'data/lag/csv'  # 输入文件夹路径
output_folder = 'data/lag/scores'  # 输出文件夹路径

# 获取文件夹中的所有CSV文件
csv_files = [f for f in os.listdir(input_folder) if f.endswith('.csv')]

# 创建输出文件夹（如果不存在）
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# 循环处理每个CSV文件
for csv_file in csv_files:
    input_file_path = os.path.join(input_folder, csv_file)
    # 使用原文件名，只改变扩展名
    output_file_path = os.path.join(output_folder, f'correlation_results_{csv_file.replace(".csv", ".csv")}')

    # 用Pandas读取CSV文件
    data = pd.read_csv(input_file_path)

    # 提取GPM和NDVI数据列并将它们转换为NumPy数组
    # 假设前3列是GPM数据，后面的是NDVI数据
    gpm_data = data.iloc[:, 0:3].to_numpy()
    ndvi_data = data.iloc[:, 3:].to_numpy()

    print(f"处理文件: {csv_file}")
    print(f"GPM数据形状: {gpm_data.shape}")
    print(f"NDVI数据形状: {ndvi_data.shape}")

    # 检查数据是否足够进行计算
    if gpm_data.shape[1] < 3 or ndvi_data.shape[1] < 4:
        print(f"警告: 文件 {csv_file} 数据列不足，跳过处理")
        continue

    # 初始化结果数组
    results = np.zeros((gpm_data.shape[0], 4))

    # 计算 r(t) 对于每个 t
    for t in range(4):  # 对于每个滞后期，t = 0, 1, 2, 3
        P_average = np.mean(gpm_data, axis=1)

        # 确保不会超出NDVI数据的列范围
        if t + 3 <= ndvi_data.shape[1]:
            N_slice = np.array([ndvi_data[i, t:t + 3] for i in range(ndvi_data.shape[0])])
        else:
            # 如果数据不足，用0填充
            N_slice = np.zeros((ndvi_data.shape[0], 3))
            available_cols = ndvi_data.shape[1] - t
            if available_cols > 0:
                for i in range(ndvi_data.shape[0]):
                    N_slice[i, :available_cols] = ndvi_data[i, t:t + available_cols]

        numerator = np.sum((gpm_data - P_average.reshape(-1, 1)) * (N_slice - np.mean(N_slice, axis=1).reshape(-1, 1)),
                           axis=1)
        denominator = np.sqrt(np.sum((gpm_data - P_average.reshape(-1, 1)) ** 2, axis=1) * np.sum(
            (N_slice - np.mean(N_slice, axis=1).reshape(-1, 1)) ** 2, axis=1))

        # 避免除以零
        with np.errstate(divide='ignore', invalid='ignore'):
            r_t = np.where(denominator != 0, numerator / denominator, 0)

        results[:, t] = r_t

    # 创建包含结果的数据框
    result_df = pd.DataFrame({
        'r(0)': results[:, 0],
        'r(1)': results[:, 1],
        'r(2)': results[:, 2],
        'r(3)': results[:, 3]
    })

    # 找到最大值和其对应的 t 值
    max_values = result_df.abs().max(axis=1)
    max_indices = result_df.abs().idxmax(axis=1)

    # 添加最大值和对应 t 值到DataFrame
    result_df['Max Value'] = max_values
    result_df['Max t'] = max_indices

    # 保存结果到CSV文件
    result_df.to_csv(output_file_path, index=False)
    print(f"完成处理: {csv_file} -> {output_file_path}")
    print(f"结果统计 - 最大值分布:")
    print(result_df['Max t'].value_counts().sort_index())
    print("-" * 50)

print("所有文件处理完成！")
