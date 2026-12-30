from osgeo import gdal
import os

def clamp_ndvi_values(input_path, output_path):
    try:
        # 打开 NDVI 文件
        ds = gdal.Open(input_path)

        if ds is not None:
            # 获取 NDVI 波段
            ndvi_band = ds.GetRasterBand(1)
            ndvi_array = ndvi_band.ReadAsArray()

            # 将小于 0 的值截断为 0
            ndvi_array[ndvi_array < 0] = 0

            # 创建输出文件
            driver = gdal.GetDriverByName('GTiff')
            out_ds = driver.CreateCopy(output_path, ds, 0)

            # 获取输出文件的 NDVI 波段，并写入修改后的数据
            out_band = out_ds.GetRasterBand(1)
            out_band.WriteArray(ndvi_array)

            # 设置无数据值，如果需要的话
            # out_band.SetNoDataValue(0)

            # 刷新缓存，确保数据写入硬盘
            out_band.FlushCache()
            out_ds = None  # 关闭输出文件

            print(f"处理文件 {input_path} 完成，输出至 {output_path}")
        else:
            print(f"无法打开文件 {input_path}")
    except Exception as e:
        print(f"处理文件 {input_path} 时出现错误: {str(e)}")

# 输入文件夹和输出文件夹路径
input_folder = r"data/ndvi_clean/input_folder"
output_folder = r"data/ndvi_clean/output_folder"

# 确保输出文件夹存在
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# 获取输入文件夹中的所有 NDVI 文件
ndvi_files = [f for f in os.listdir(input_folder) if f.endswith(".tif")]

# 处理每个 NDVI 文件
for ndvi_file in ndvi_files:
    # 构建输入文件和输出文件的完整路径
    input_path = os.path.join(input_folder, ndvi_file)
    output_path = os.path.join(output_folder, ndvi_file)

    # 调用函数进行 NDVI 值截断
    clamp_ndvi_values(input_path, output_path)
