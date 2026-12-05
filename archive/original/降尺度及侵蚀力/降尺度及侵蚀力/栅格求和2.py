import os
from osgeo import gdal
import numpy as np


def calculate_and_save_tif_sum(input_folder, output_folder, output_filename="sum_output.tif"):
    tif_files = [file for file in os.listdir(input_folder) if file.endswith('.tif')]
    if not tif_files:
        print("No .tif files found in the folder.")
        return

    # Initialize sum array with the shape of the first TIFF file
    first_tif_path = os.path.join(input_folder, tif_files[0])
    first_dataset = gdal.Open(first_tif_path)
    if first_dataset is None:
        print(f"Failed to open {tif_files[0]}.")
        return

    band = first_dataset.GetRasterBand(1)
    sum_array = band.ReadAsArray().astype(np.float64)  # Using float64 to avoid overflow
    rows, cols = sum_array.shape

    first_dataset = None  # Close the dataset to release resources

    # Sum all TIFF files
    for tif_file in tif_files[1:]:
        tif_path = os.path.join(input_folder, tif_file)
        dataset = gdal.Open(tif_path)
        if dataset is None:
            print(f"Failed to open {tif_file}. Skipping...")
            continue

        band = dataset.GetRasterBand(1)
        band_data = band.ReadAsArray().astype(np.float64)
        sum_array += band_data

        dataset = None  # Close the dataset to release resources

    # Save the sum array to a new TIFF file
    driver = gdal.GetDriverByName("GTiff")
    output_path = os.path.join(output_folder, output_filename)
    out_dataset = driver.Create(output_path, cols, rows, 1, gdal.GDT_Float64)

    if out_dataset is None:
        print("Failed to create the output file.")
        return

    out_band = out_dataset.GetRasterBand(1)
    out_band.WriteArray(sum_array)

    # Set the geotransform and projection from the first dataset
    first_dataset = gdal.Open(first_tif_path)
    out_dataset.SetGeoTransform(first_dataset.GetGeoTransform())
    out_dataset.SetProjection(first_dataset.GetProjection())

    out_band.FlushCache()
    out_dataset = None  # Close the dataset to release resources

    print(f"Sum of all .tif files saved to {output_path}")


# 示例用法
input_folder = r"H:\硕士毕业方向\LSTM\LSTM降雨侵蚀力\谢云逐日降雨侵蚀力1（侵蚀性日降雨为大于10mm）\半月降雨侵蚀力\2017"  # 替换为包含.tif文件的文件夹路径
output_folder = r"H:\硕士毕业方向\LSTM\LSTM降雨侵蚀力\谢云逐日降雨侵蚀力1（侵蚀性日降雨为大于10mm）\半月降雨侵蚀力\2017"  # 替换为输出文件夹路径
os.makedirs(output_folder, exist_ok=True)  # 创建输出文件夹如果不存在
calculate_and_save_tif_sum(input_folder, output_folder)