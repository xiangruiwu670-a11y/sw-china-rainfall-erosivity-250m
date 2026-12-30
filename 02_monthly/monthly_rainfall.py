# -*- coding: UTF-8 -*-
import arcpy
from arcpy import env
from arcpy.sa import *
import os

# 允许栅格数据的覆盖
arcpy.env.overwriteOutput = True

# beta文件的根目录
beta_root_folder = r"data/monthly_rainfall/beta_root_folder"#目录最好为r"data/monthly_rainfall/beta_root_folder"

# 其它数据的根目录
other_data_root_folder = r"data/monthly_rainfall/other_data_root_folder"#r"data/monthly_rainfall/other_data_root_folder"

# 新的结果文件夹路径
result_folder = r"data/monthly_rainfall/result_folder"
if not os.path.exists(result_folder):
    os.makedirs(result_folder)  # 如果结果文件夹不存在，则创建它

# DEM、Aspect、Slope数据路径（这些数据是不随时间变化的）
DEM_clip = Raster(os.path.join(other_data_root_folder, "DEM", "DEM.tif"))
Aspect_clip = Raster(os.path.join(other_data_root_folder, "Aspect", "Aspect.tif"))
Slope_clip = Raster(os.path.join(other_data_root_folder, "Slope", "Slope.tif"))

# 遍历beta文件夹下的所有子文件夹（每个子文件夹代表一个时间点）
for folder_name in os.listdir(beta_root_folder):
    folder_path = os.path.join(beta_root_folder, folder_name)
    if os.path.isdir(folder_path):
        # 解析年月
        year_month = folder_name  # 假设文件夹名称就是年月

        # 构建与时间相关的其他数据的路径
        monthly_Aspect_Correction_path = os.path.join(other_data_root_folder, "Aspect_Correction",
                                                      year_month + "_Monthly_Aspect_Correction.tif")
        Max_NDVI_clip_path = os.path.join(other_data_root_folder, "NDVI", year_month + ".tif")  # 注意NDVI的名称
        monthly_Slope_Correction_path = os.path.join(other_data_root_folder, "Slope_Correction",
                                                     year_month + "_Monthly_Slope_Correction.tif")
        monthly_Wind_D_path = os.path.join(other_data_root_folder, "Wind_D", year_month + "_Monthly_Wind_D.tif")
        # monthly_Average_LST_path = os.path.join(other_data_root_folder, "LST", year_month + "_Monthly_Average_LST.tif")
        # monthly_MOD05_path = os.path.join(other_data_root_folder, "MOD05", year_month + "_Monthly_MOD05.tif")
        #这些tif文件的名称每一个要对应

        # 读取栅格数据
        beta_Aspect_Correction = Raster(os.path.join(folder_path, "beta_Aspect_Correction_Raster.tif"))
        # 读取栅格数据
        beta_Aspect = Raster(os.path.join(folder_path, "beta_Aspect_Raster.tif"))
        beta_DEM = Raster(os.path.join(folder_path, "beta_DEM_Raster.tif"))
        beta_Intercept = Raster(os.path.join(folder_path, "beta_Intercept_Raster.tif"))
        beta_NDVI = Raster(os.path.join(folder_path, "beta_NDVI_Raster.tif"))
        beta_Slope_Correction = Raster(os.path.join(folder_path, "beta_Slope_Correction_Raster.tif"))
        beta_Slope = Raster(os.path.join(folder_path, "beta_Slope_Raster.tif"))
        beta_Wind_D = Raster(os.path.join(folder_path, "beta_Wind_D_Raster.tif"))
        mgwr_residual = Raster(os.path.join(folder_path, "mgwr_residual_Raster.tif"))
        # y_residual = Raster(os.path.join(folder_path, "y_residual_Raster.tif"))
        # beta_LST = Raster(os.path.join(folder_path, "beta_LST_Raster.tif"))
        # beta_MOD05 = Raster(os.path.join(folder_path, "beta_MOD05_Raster.tif"))


        # 读取月度数据
        Monthly_Aspect_Correction = Raster(monthly_Aspect_Correction_path)
        # Monthly_Average_LST = Raster(monthly_Average_LST_path)
        # Monthly_MOD05 = Raster(monthly_MOD05_path)
        Max_NDVI_clip = Raster(Max_NDVI_clip_path)
        Monthly_Slope_Correction = Raster(monthly_Slope_Correction_path)
        Monthly_Wind_D = Raster(monthly_Wind_D_path)

        # 执行栅格运算
        result = (beta_Aspect_Correction * Monthly_Aspect_Correction) + \
                 (beta_Aspect * Aspect_clip) + \
                 (beta_DEM * DEM_clip) + \
                 beta_Intercept + \
                 (beta_NDVI * Max_NDVI_clip) + \
                 (beta_Slope_Correction * Monthly_Slope_Correction) + \
                 (beta_Slope * Slope_clip) + \
                 (beta_Wind_D * Monthly_Wind_D) + \
                 mgwr_residual



        # 保存结果，使用年月来命名结果文件，并保存到新的文件夹中
        result_path = os.path.join(result_folder, "{0}.tif".format(year_month))
        result.save(result_path)

        print("计算完成并保存于：{}".format(result_path))

