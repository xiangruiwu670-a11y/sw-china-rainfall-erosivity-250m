# -*- coding: UTF-8 -*-
import arcpy
import os

# 设置工作空间路径
arcpy.env.workspace = r"C:\Users\Administrator\Desktop\1"  # 替换为你的文件夹路径
output_folder = r"C:\Users\Administrator\Desktop\2"  # 替换为你的输出文件夹路径

# 获取工作空间中所有的栅格数据
raster_list = arcpy.ListRasters()

# 选择目标栅格数据（假设这里有一个名为 target_raster.tif 的目标栅格数据）
target_raster = r"C:\Users\Administrator\Desktop\process\tif\Wind_250\2017\201701_Monthly_Wind_D.tif"  # 替换为你的目标栅格数据名称,最好在桌面

# 获取目标栅格数据的行列大小
desc = arcpy.Describe(target_raster)
target_cell_size = desc.meanCellWidth  # 获取目标栅格数据的行大小

# 遍历文件夹中的所有栅格数据
for raster in raster_list:
    # 构建输出文件路径
    output_raster = os.path.join(output_folder, "{}.tif".format(os.path.splitext(raster)[0]))

    # 执行重采样
    arcpy.ProjectRaster_management(
        in_raster=raster,
        out_raster=output_raster,
        out_coor_system=desc.spatialReference,  # 使用目标栅格数据的坐标系统
        resampling_type="BILINEAR",  # 使用双线性内插法
        cell_size=target_cell_size  # 使用目标栅格数据的行列大小进行重采样
    )

    print("{} 重采样完成.".format(raster))