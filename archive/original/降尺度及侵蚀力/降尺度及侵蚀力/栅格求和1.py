# -*- coding: UTF-8 -*-
import os
import arcpy

def calculate_and_save_tif_sum(input_folder, output_folder, output_filename="2020.tif"):
    arcpy.env.workspace = input_folder
    tif_files = arcpy.ListRasters("*.tif")  # 列出所有扩展名为 .tif 的栅格文件

    if not tif_files:
        print("No .tif files found in the folder.")
        return

    # 初始化栅格求和
    sum_raster = None

    for i, tif_file in enumerate(tif_files):
        print("Processing file: {}".format(tif_file))  # 调试信息
        tif_path = os.path.join(input_folder, tif_file)
        raster = arcpy.Raster(tif_path)

        if sum_raster is None:
            sum_raster = raster
        else:
            # 确保栅格在同一范围和投影下进行计算
            sum_raster_extent = sum_raster.extent
            raster_extent = raster.extent

            if sum_raster_extent != raster_extent:
                print("Extents differ for file: {}, aligning extents.".format(tif_file))
                try:
                    # 使用栅格剪切工具将当前栅格对齐到 sum_raster 的范围
                    aligned_raster = arcpy.sa.ExtractByRectangle(raster, sum_raster_extent, "INSIDE")
                    raster = aligned_raster
                except Exception as e:
                    print("Failed to align extents for file: {}. Error: {}".format(tif_file, e))
                    continue

            sum_raster += raster

    # 将最终结果保存到输出文件
    if sum_raster is not None:
        output_path = os.path.join(output_folder, output_filename)
        sum_raster.save(output_path)
        print("Sum of all .tif files saved to {}".format(output_path))


# 示例用法
input_folder = r"C:\Users\later\Desktop\GPM侵蚀力计算\2020\校正半月侵蚀力"  # 替换为包含.tif文件的文件夹路径
output_folder = r"C:\Users\later\Desktop\GPM侵蚀力计算\2020\校正年侵蚀力"  # 替换为输出文件夹路径

# 创建输出文件夹如果不存在
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

calculate_and_save_tif_sum(input_folder, output_folder)
#可能内存不够，可以用另一个栅格求和公式