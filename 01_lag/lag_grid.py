TARGET_YEAR, START_MONTH, END_MONTH = 2022, 10, 12
import os
from osgeo import gdal
import numpy as np
import warnings
from tqdm import tqdm


def replace_ndvi_data(standard_ndvi_path, ndvi_folder_path, output_folder):
    # 创建输出文件夹
    os.makedirs(output_folder, exist_ok=True)

    # 读取标准滞后期 NDVI 数据
    standard_ds = gdal.Open(standard_ndvi_path)
    standard_array = standard_ds.GetRasterBand(1).ReadAsArray()
    standard_ds = None

    # 预处理标准数组：识别有效像素和异常值
    exception_value = -3.4028230607370965e+38
    valid_mask = (~np.isclose(standard_array, exception_value)) & (standard_array != 0)
    valid_indices = np.where(valid_mask)
    valid_lags = standard_array[valid_mask]

    print(f"找到 {len(valid_lags)} 个需要处理的像素")

    # 获取所有NDVI文件列表
    ndvi_files = []
    for root, dirs, files in os.walk(ndvi_folder_path):
        for file in files:
            if file.endswith('.tif'):
                ndvi_files.append((root, file))

    # 预构建文件缓存
    file_cache = {}
    print("预加载NDVI文件缓存...")
    for root, file in tqdm(ndvi_files, desc="加载文件缓存"):
        file_key = file[:6]  # YYYYMM
        if file_key not in file_cache:
            file_path = os.path.join(root, file)
            ds = gdal.Open(file_path)
            if ds:
                file_cache[file_key] = {
                    'ds': ds,
                    'array': ds.GetRasterBand(1).ReadAsArray(),
                    'path': file_path
                }

    # 处理每个文件
    print("处理NDVI数据...")
    for root, file in tqdm(ndvi_files, desc="处理文件"):
        # 获取文件名中的日期信息
        file_key = file[:6]
        month = int(file_key) % 100
        year = int(file_key) // 100

        if year != TARGET_YEAR or not START_MONTH <= month <= END_MONTH:
            print(f"跳过非目标月份: {file}")
            continue

        # 获取当前文件数据
        if file_key not in file_cache:
            continue

        current_data = file_cache[file_key]
        ndvi_array = current_data['array'].copy()

        # 批量计算替换信息
        replace_months = month + valid_lags
        replace_years = np.where(replace_months <= 12, year, year + 1)
        replace_months = np.where(replace_months <= 12,
                                  replace_months,
                                  replace_months - 12)
        replace_months = np.where(replace_months == 0, 12, replace_months)
        replace_months = replace_months.astype(int)

        # 批量处理有效像素
        for idx, (j, i) in enumerate(zip(valid_indices[0], valid_indices[1])):
            replace_year = replace_years[idx]
            replace_month = replace_months[idx]

            # 构建替换文件键
            replace_key = f"{replace_year}{replace_month:02d}"

            if replace_key in file_cache:
                replace_array = file_cache[replace_key]['array']
                ndvi_array[j, i] = replace_array[j, i]

        # 保存结果
        output_path = os.path.join(output_folder, file)
        driver = gdal.GetDriverByName('GTiff')

        # 创建输出文件
        src_ds = gdal.Open(current_data['path'])
        out_ds = driver.CreateCopy(output_path, src_ds)

        # 写入处理后的数据
        out_band = out_ds.GetRasterBand(1)
        out_band.WriteArray(ndvi_array)
        out_band.FlushCache()

        # 释放资源
        out_ds = None
        src_ds = None

    # 清理文件缓存
    for cache_item in file_cache.values():
        cache_item['ds'] = None
    print("处理完成！")


# 使用示例
if __name__ == "__main__":
    standard_ndvi_path = 'data/lag/lag.tif'
    ndvi_folder_path = 'data/lag/ndvi'
    output_folder = 'data/lag/grid'

    replace_ndvi_data(standard_ndvi_path, ndvi_folder_path, output_folder)
