from osgeo import gdal
import pandas as pd
import os
import numpy as np

# 定义输入栅格TIFF文件夹路径和输出Excel文件夹路径
tiff_folder = r"data/grid_to_table/tiff_folder"  # 指定包含TIFF文件的文件夹
output_excel_folder = r"data/grid_to_table/output_excel_folder"  # 指定保存Excel文件的文件夹

# 遍历TIFF文件夹中的所有TIFF文件
for tiff_file in os.listdir(tiff_folder):
    if tiff_file.endswith(".tif"):
        # 构建完整的TIFF文件路径
        tiff_path = os.path.join(tiff_folder, tiff_file)

        # 打开TIFF文件
        ds = gdal.Open(tiff_path)

        if ds is None:
            print(f"无法打开TIF文件: {tiff_path}")
            continue

        # 获取栅格的地理参考信息
        geotransform = ds.GetGeoTransform()
        x_min = geotransform[0]
        y_max = geotransform[3]
        x_size = geotransform[1]
        y_size = geotransform[5]

        # 获取栅格数据
        band = ds.GetRasterBand(1)
        data = band.ReadAsArray()

        # 获取栅格的行数和列数
        rows, cols = data.shape

        # 创建一个空的列表来存储数据框
        dfs = []

        # 循环遍历栅格数据并获取每个栅格中心点的经度、纬度和值
        x = np.arange(x_min + x_size * 0.5, x_min + (cols + 0.5) * x_size, x_size)
        y = np.arange(y_max + y_size * 0.5, y_max + (rows + 0.5) * y_size, y_size)

        for i in range(rows):
            for j in range(cols):
                lon = x[j]
                lat = y[i]
                value = data[i, j]
                dfs.append(pd.DataFrame({"Longitude": [lon], "Latitude": [lat], "Value": [value]}))

        # 合并整个列表为一个数据框
        df = pd.concat(dfs, ignore_index=True)

        # 使用原文件名创建对应的Excel文件
        excel_file = os.path.join(output_excel_folder, os.path.splitext(tiff_file)[0] + ".xlsx")
        df.to_excel(excel_file, index=False)

        print(f"TIFF文件 '{tiff_file}' 已保存为: {excel_file}")

#该代码保留像素值，经纬度
