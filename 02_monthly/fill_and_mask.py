# -*- coding: UTF-8 -*-
import arcpy
import os

# 设置工作环境
arcpy.env.workspace = r"data/fill_and_mask/input_folder"
arcpy.env.overwriteOutput = True

# 输入tif文件夹和矢量Shp文件路径
input_folder = r"data/fill_and_mask/input_folder"
vector_shp = r"data/fill_and_mask/vector_shp/2022.shp"
output_folder = r"data/fill_and_mask/output_folder"

# 创建输出文件夹
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# 获取输入tif文件列表
tif_files = arcpy.ListRasters("*", "TIF")
for tif_file in tif_files:
    print(tif_files)
# 调试：检查文件列表
if not tif_files:
    print("未找到任何tif文件，请检查文件路径和工作空间设置")
else:
    print("找到以下tif文件：")
    for tif in tif_files:
        print(tif)
# 循环处理每个tif文件
for input_tif in tif_files:
    input_tif_path = os.path.join(input_folder, input_tif)

    # 执行栅格计算器操作
    # 1. 使用 SetNull
    setnull_expression = "SetNull(\"{}\" < 0, \"{}\")".format(input_tif_path, input_tif_path)
    setnull_result = os.path.join(output_folder, "setnull_" + input_tif)
    arcpy.gp.RasterCalculator_sa(setnull_expression, setnull_result)

    # 2. 使用 FocalStatistics 和 Con
    focal_mean_expression = "Con(IsNull(\"{}\"), FocalStatistics(\"{}\", NbrRectangle(10,10, 'CELL'), 'MEAN'), \"{}\")".format(setnull_result, setnull_result, setnull_result)
    focal_mean_result = os.path.join(output_folder, "focal_mean_" + input_tif)
    arcpy.gp.RasterCalculator_sa(focal_mean_expression, focal_mean_result)

    # 3. 使用按掩膜提取
    extract_by_mask_result = os.path.join(output_folder, input_tif)
    arcpy.gp.ExtractByMask_sa(focal_mean_result, vector_shp, extract_by_mask_result)

    print("处理完成：", input_tif)

print("全部处理完成。结果位于：", output_folder)
