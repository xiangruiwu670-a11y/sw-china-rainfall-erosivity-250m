import os
import numpy as np
import rasterio

# 假设你的日数据和月数据所在文件夹路径
daily_data_folder = r'data/daily_fraction/daily_data_folder'  # 替换为你的日数据文件夹路径
monthly_data_folder = r'data/daily_fraction/monthly_data_folder'  # 替换为你的月数据文件夹路径
output_folder = r'data/daily_fraction/output_folder'  # 替换为你的输出结果文件夹路径

# 获取日数据文件和月数据文件列表
daily_files = [filename for filename in os.listdir(daily_data_folder) if filename.endswith('.tif')]
monthly_files = [filename for filename in os.listdir(monthly_data_folder) if filename.endswith('Monthly_Rainfall.tif')]
print(daily_files)
print(monthly_files)

# 遍历日数据文件
for daily_file in daily_files:
    # 解析日数据文件名中的年月信息，例如将'20220101.tif'解析为'202201'
    year_month = daily_file[:6]

    # 查找对应的月数据文件
    matching_monthly_file = [file for file in monthly_files if year_month in file]

    if matching_monthly_file:
        matching_monthly_file = matching_monthly_file[0]  # 如果找到了匹配的月数据文件，则取第一个

        # 构建完整的文件路径
        daily_rainfall_file = os.path.join(daily_data_folder, daily_file)
        monthly_rainfall_file = os.path.join(monthly_data_folder, matching_monthly_file)

        # 以下是之前给出的代码，处理单个日数据和对应的月数据
        with rasterio.open(daily_rainfall_file) as daily_src, rasterio.open(monthly_rainfall_file) as monthly_src:
            daily_data = daily_src.read(1)
            monthly_data = monthly_src.read(1)

            # 计算每日降雨在当月总降雨中的比例
            rainfall_percentage = np.divide(daily_data, monthly_data, out=np.zeros_like(daily_data),
                                            where=monthly_data != 0)

            # 基于日数据文件名保存结果
            output_filename = f"{daily_file[:-4]}_Percentage.tif"  # 去掉后缀'.tif'并添加'_Percentage.tif'
            output_file = os.path.join(output_folder, output_filename)  # 替换为你想保存的输出文件夹路径

            # 写入结果到一个新的栅格文件
            with rasterio.open(
                    output_file,
                    'w',
                    driver='GTiff',
                    height=daily_src.height,
                    width=daily_src.width,
                    count=1,
                    dtype=rasterio.float32,
                    crs=daily_src.crs,
                    transform=daily_src.transform,
            ) as dst:
                dst.write(rainfall_percentage, 1)
