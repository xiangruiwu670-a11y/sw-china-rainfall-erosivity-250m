import os
import numpy as np
from osgeo import gdal

# 输入文件夹路径
input_folder = r'data/ndvi_monthly/input_folder'
# 输出文件夹路径
output_folder = r'data/ndvi_monthly/output_folder'

# 检查输出文件夹是否存在，如果不存在则创建
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# 获取输入文件夹中的所有TIF文件
tif_files = [f for f in os.listdir(input_folder) if f.endswith('.tif')]
tif_files.sort()  # 按文件名排序

# 初始化一个字典来存储NDVI数据
ndvi_data = {}

# 遍历排序后的TIF文件，按每对相邻文件进行逐像元比较
for i in range(0, len(tif_files), 2):
    file1 = tif_files[i]
    file2 = tif_files[i + 1]

    # 打开TIF文件1
    dataset1 = gdal.Open(os.path.join(input_folder, file1))
    band1 = dataset1.GetRasterBand(1)
    ndvi_array1 = band1.ReadAsArray()

    # 打开TIF文件2
    dataset2 = gdal.Open(os.path.join(input_folder, file2))
    band2 = dataset2.GetRasterBand(1)
    ndvi_array2 = band2.ReadAsArray()

    # 逐像元比较并保留最大值
    max_ndvi = np.maximum(ndvi_array1, ndvi_array2)

    # 解析文件名以获取日期
    date_str1 = file1[:7]
    date_str2 = file2[:7]

    # 创建输出文件名，使用较早的日期作为文件名
    if date_str1 < date_str2:
        output_filename = os.path.join(output_folder, f'{date_str1}_Max_NDVI.tif')
    else:
        output_filename = os.path.join(output_folder, f'{date_str2}_Max_NDVI.tif')

    # 写入最大NDVI数据到TIF文件
    driver = gdal.GetDriverByName("GTiff")
    out_dataset = driver.Create(output_filename, dataset1.RasterXSize, dataset1.RasterYSize, 1, gdal.GDT_Float32)
    out_dataset.SetGeoTransform(dataset1.GetGeoTransform())
    out_dataset.SetProjection(dataset1.GetProjection())
    out_band = out_dataset.GetRasterBand(1)
    out_band.WriteArray(max_ndvi)

    # 关闭数据集
    dataset1 = None
    dataset2 = None

print("最大NDVI数据已保存到指定文件夹。")
#该代码是对半月的NDVI数据进行两两逐像元对比，保留最大值。最终对运行结果手动修改为1-12月。
#注意：虽然该代码运行成功后，图像显示不正确（受周围边界无值的影响），直接进行按掩膜提取即可得到区域内正确的影像
