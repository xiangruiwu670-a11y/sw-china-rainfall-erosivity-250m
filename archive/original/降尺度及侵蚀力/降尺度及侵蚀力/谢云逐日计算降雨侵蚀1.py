#该代码是利用谢云等提出的根据日降雨量来计算逐日的降雨侵蚀力，计算后的数据需要根据研究区域按掩膜提取
import os
from osgeo import gdal, osr
import numpy as np
import datetime

# 定义α值的字典
alpha_values = {
    1: 0.3101, 2: 0.3101, 3: 0.3101, 4: 0.3101, 5: 0.3937,
    6: 0.3937, 7: 0.3937, 8: 0.3937, 9: 0.3937, 10: 0.3101,
    11: 0.3101, 12: 0.3101
}

# 打开tif文件并获取数据集
def open_tif(tif_file):
    dataset = gdal.Open(tif_file)
    return dataset

# 计算降雨侵蚀力
def calculate_erosion(rainfall, month):
    alpha = alpha_values[month]
    if rainfall >= 10:#侵蚀性降雨阈值设置为10mm
        return alpha * (rainfall ** 1.7265)#1.7265
    else:
        return 0

# 添加空间参考信息
def add_georeference(output_dataset, input_dataset):
    output_dataset.SetGeoTransform(input_dataset.GetGeoTransform())
    output_dataset.SetProjection(input_dataset.GetProjection())

# 处理单个tif文件
def process_tif(tif_file, output_folder):
    dataset = open_tif(tif_file)
    if dataset is None:
        print("无法打开文件:", tif_file)
        return

    # 获取影像宽度和高度
    cols = dataset.RasterXSize
    rows = dataset.RasterYSize

    # 读取数据
    band = dataset.GetRasterBand(1)
    rainfall_data = band.ReadAsArray()

    # 获取日期信息
    # date_str = os.path.basename(tif_file).split('.')[0]  # 文件名形如'20170101.tif'
    date_str = os.path.basename(tif_file).split('_')[0]  # 文件名形如'20220101_final_re.tif'
    date = datetime.datetime.strptime(date_str, '%Y%m%d')
    month = date.month

    # 计算降雨侵蚀力
    erosion_data = np.zeros((rows, cols))
    for i in range(rows):
        for j in range(cols):
            erosion_data[i, j] = calculate_erosion(rainfall_data[i, j], month)

    # 输出为tif文件
    output_tif_file = os.path.join(output_folder, date_str + ".tif")
    driver = gdal.GetDriverByName("GTiff")
    output_dataset = driver.Create(output_tif_file, cols, rows, 1, gdal.GDT_Float32)
    output_band = output_dataset.GetRasterBand(1)
    output_band.WriteArray(erosion_data)
    add_georeference(output_dataset, dataset)  # 添加空间参考信息
    output_band.FlushCache()
    output_dataset = None

    print("处理完成:", output_tif_file)

# 处理所有tif文件
def process_all_tif(tif_folder, output_folder):
    tif_files = [os.path.join(tif_folder, f) for f in os.listdir(tif_folder) if f.endswith('.tif')]
    for tif_file in tif_files:
        process_tif(tif_file, output_folder)

# 示例用法
input_tif_folder = r'F:\数据处理2023\test'  # 替换为你的tif文件所在文件夹路径
output_tif_folder = r'F:\数据处理2023\test_result'  # 替换为你想要保存输出tif文件的文件夹路径
process_all_tif(input_tif_folder, output_tif_folder)
