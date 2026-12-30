# -*- coding: UTF-8 -*-
import arcpy
from arcpy.sa import *
import os

# 输入CSV文件夹路径，包含多个CSV文件
csv_folder = r'data/interpolate_coefficients/csv_folder'

# 输出栅格数据文件夹路径
output_folder = r'data/interpolate_coefficients/output_folder'

# 矢量边界文件路径
shp_file = r'data/interpolate_coefficients/shp_file/2022.shp'

# # # 列名列表，包含多个感兴趣的列
# interested_columns = ['mgwr_residual', 'beta_Intercept', 'beta_NDVI', 'beta_LST',
#                       'beta_MOD05', 'beta_Wind_D', 'beta_Slope', 'beta_Slope_Correction',
#                       'beta_Aspect_Correction', 'beta_Aspect', 'beta_DEM']  # 替换为你的列名
# # 列名列表，包含多个感兴趣的列
interested_columns = ['mgwr_residual', 'beta_Intercept', 'beta_NDVI', 'beta_Wind_D',
                      'beta_Slope', 'beta_Slope_Correction',
                      'beta_Aspect_Correction', 'beta_Aspect', 'beta_DEM']  # 替换为你的列名
# 设置工作环境
arcpy.env.workspace = csv_folder

# 获取CSV文件列表
csv_files = arcpy.ListFiles("*.csv")

# 循环处理每个CSV文件
for csv_file in csv_files:
    # 从CSV创建点要素类
    arcpy.MakeXYEventLayer_management(csv_file, "x_coor", "y_coor", "EventLayer")

    # 使用矢量边界文件作为插值区域
    arcpy.env.extent = shp_file

    # 循环处理每个感兴趣的列
    for column in interested_columns:
        # 使用IDW插值方法创建栅格数据
        out_idw = Idw("EventLayer", column, 0.002080995)
        # 使用Kriging插值方法创建栅格数据
        #out_kriging = Kriging("EventLayer", column, "Spherical", 0.0089831528)  # "Spherical"是变异函数模型，可以根据需要更改

        # 构建输出栅格文件名
        base_name = os.path.splitext(os.path.basename(csv_file))[0]
        output_raster = os.path.join(output_folder, "{}_Raster.tif".format(column))

        # 保存生成的栅格数据
        out_idw.save(output_raster)
        #out_kriging.save(output_raster)

#代码为直接对MGWR输出的csv文件进行IDW、克里金等插值
