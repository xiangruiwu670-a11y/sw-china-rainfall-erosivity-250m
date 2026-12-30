# -*- coding: UTF-8 -*-
import os
import arcpy
from arcpy import env
from arcpy.sa import *


# 定义日数据、月数据和输出结果文件夹路径
daily_data_folder = r'data/daily_rainfall/daily_data_folder'  # 替换为你的日数据文件夹路径,比例数据
monthly_data_folder = r'data/daily_rainfall/monthly_data_folder'  # 替换为你的月数据文件夹路径，降尺度后的月数据
output_folder = r'data/daily_rainfall/output_folder'  # 替换为你的输出结果文件夹路径

# 设置工作空间
arcpy.env.workspace = daily_data_folder
arcpy.env.overwriteOutput = True

# 获取日数据文件列表
daily_files = arcpy.ListRasters("*_Percentage.tif", "TIF")
print(daily_files)

# 设置工作空间回到默认
arcpy.env.workspace = monthly_data_folder

# 获取月数据文件列表
monthly_files = arcpy.ListRasters("*", "TIF")
print(monthly_files)

# 设置工作空间回到默认
arcpy.env.workspace = r'data/daily_rainfall/input_folder'  # 设置回到默认的工作空间路径

# 遍历日数据文件
for daily_file in daily_files:
    # 解析日数据文件名中的年月日信息，解析为'20220104'
    year_month_day = daily_file.split('_')[0]

    # 提取年月信息，例如将'20220104'提取为'202201'
    year_month = year_month_day[:6]

    # 查找对应的月数据文件
    matching_monthly_file = [file for file in monthly_files if file.startswith(year_month)]

    if matching_monthly_file:
        matching_monthly_file = matching_monthly_file[0]  # 如果找到了匹配的月数据文件，则取第一个

        # 构建完整的文件路径
        daily_rainfall_file = os.path.join(daily_data_folder, daily_file)
        monthly_rainfall_file = os.path.join(monthly_data_folder, matching_monthly_file)

        expression = "\"{}\" * \"{}\"".format(daily_rainfall_file, monthly_rainfall_file)
        output_filename = "{}.tif".format(year_month_day)

        output_file = os.path.join(output_folder, output_filename)

        # 使用栅格计算器进行计算
        arcpy.gp.RasterCalculator_sa(expression, output_file)
