# -*- coding: UTF-8 -*-
import arcpy
from arcpy.sa import *
import os

# 设置工作空间和输入/输出文件夹路径
arcpy.env.workspace = r"C:\Users\Administrator\Desktop\4"
output_folder = r"C:\Users\Administrator\Desktop\5"

# 获取所有的TIFF文件hg
raster_list = arcpy.ListRasters("*", "TIF")

# 循环处理每个TIFF文件
for raster in raster_list:
    # 构建输出路径，保持文件名不变
    output_raster = os.path.join(output_folder, raster)

    # 执行栅格计算器操作
    out_raster = Con(IsNull(raster), FocalStatistics(raster, NbrRectangle(15, 15, "CELL"), "MEAN"), raster)

    # 保存结果到输出文件夹中
    out_raster.save(output_raster)
#该代码用于弥补降尺度日数据的边缘缺失值，运行完后要按掩膜提取