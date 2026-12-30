from osgeo import gdal, gdalconst
import os

gdal.SetConfigOption('GTIFF_SRS_SOURCE', 'GEOKEYS')
# 输入DEM文件夹路径，其中包含多个DEM文件
dem_folder = r'data/align_predictors/dem_folder'#输入文件
# 输入GPM文件路径
gpm_file = r'data/align_predictors/gpm_file/2022.tif'#重采样标准文件
# 输出重采样后的DEM文件夹路径
output_dem_folder = r'data/align_predictors/output_dem_folder'

# 确保输出文件夹存在
if not os.path.exists(output_dem_folder):
    os.makedirs(output_dem_folder)

# 打开GPM数据集
gpm_ds = gdal.Open(gpm_file, gdalconst.GA_ReadOnly)

# 获取GPM数据的空间分辨率和行列号
gpm_geotransform = gpm_ds.GetGeoTransform()
gpm_x_res = gpm_geotransform[1]
gpm_y_res = gpm_geotransform[5]
gpm_width = gpm_ds.RasterXSize
gpm_height = gpm_ds.RasterYSize

# 遍历DEM文件夹中的所有DEM文件
for root, dirs, files in os.walk(dem_folder):
    for dem_file in files:
        if dem_file.endswith(".tif"):
            dem_file_path = os.path.join(root, dem_file)
            output_dem_file = os.path.join(output_dem_folder, dem_file)
            # 检查输出文件是否已存在，如果存在则跳过
            output_file_path = os.path.join(output_dem_folder, dem_file)
            if os.path.exists(output_file_path):
                print(f"文件已存在，跳过：{dem_file}")
                continue
            # 打开当前的DEM数据集
            dem_ds = gdal.Open(dem_file_path, gdalconst.GA_ReadOnly)

            # 创建一个新的DEM数据集，与GPM数据具有相同的分辨率和行列号
            driver = gdal.GetDriverByName('GTiff')
            output_dem_ds = driver.Create(output_dem_file, gpm_width, gpm_height, 1, gdal.GDT_Float32)

            # 设置新DEM数据的空间参考信息
            output_dem_ds.SetGeoTransform(gpm_geotransform)
            output_dem_ds.SetProjection(gpm_ds.GetProjection())

            # 执行重采样
            gdal.ReprojectImage(dem_ds, output_dem_ds, dem_ds.GetProjection(), gpm_ds.GetProjection(), gdalconst.GRA_NearestNeighbour)

            # 关闭当前DEM数据集
            dem_ds = None

            print(f"DEM数据 {dem_file} 已重采样为与GPM数据相同的空间分辨率和行列号，并保存到 {output_dem_file}")

# 关闭GPM数据集
gpm_ds = None
#该代码以DEM重采样数据为例，将数据采用最邻近法重采样至与目标数据（这里是GPM）同样的分辨率，最后需要再次按掩膜提取来获取区域范围内的数据(一般只适合高分辨率采样到低分辨率)
