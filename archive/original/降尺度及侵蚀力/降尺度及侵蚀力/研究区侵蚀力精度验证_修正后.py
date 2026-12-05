import glob
import numpy as np
import pandas as pd
import rasterio
from scipy.stats import pearsonr
from sklearn.metrics import mean_squared_error, mean_absolute_error

def validate_accuracy(excel_file, tiff_file):
    # 读取Excel文件
    df = pd.read_excel(excel_file)

    # 选择感兴趣的站点
    # station_ids = [57333, 57349, 57431, 57502, 57517, 57522, 57535, 57622]#chongqing
    # station_ids = [55690, 56137, 56152, 56443, 56641, 56109, 56182, 56209, 56227, 56247, 56267, 56314, 56331, 56459, 56426,
    #                 56479, 56543, 56649, 56664, 56671]#2020-2022
    station_ids = [55690, 56109, 56137, 56152, 56182, 56227, 56267, 56459, 56649, 56671]#2017-2019
    # station_ids = [56109, 56137, 56152, 56182, 56227, 56267, 56459, 56649, 56671]#2017-2019
    # station_ids = [56109, 56137, 56152, 56182, 56267, 56459, 56649, 56671]#2017-2019

    selected_stations = df[df['StationId'].isin(station_ids)]

    # 读取栅格数据
    with rasterio.open(tiff_file) as src:
        raster_data = src.read(1)  # 假设栅格数据在第一个波段中

    # 提取站点的坐标
    station_coords = selected_stations[selected_stations['StationId'].isin(station_ids)][['Lat_daily', 'Lon_daily']].values
    #station_coords = selected_stations[selected_stations['StationId'].isin(station_ids)][['Lat', 'Lon']].values
    for i, (lat, lon) in enumerate(station_coords):
        # 检查站点是否在栅格数据范围内
        if not src.bounds.left <= lon <= src.bounds.right or not src.bounds.bottom <= lat <= src.bounds.top:
            print(f"Station at index {i} with coordinates ({lat}, {lon}) and ID {selected_stations.iloc[i]['StationId']} is outside of the raster bounds.")
            continue  # 跳过处理超出范围的站点

        # 计算站点的行列索引
        row, col = src.index(lon, lat)
        # 检查行列索引是否在栅格数据的维度范围内
        if not (0 <= row < raster_data.shape[0] and 0 <= col < raster_data.shape[1]):
            print(f"Station at index {i} with coordinates ({lat}, {lon}) is outside of the raster array shape.")
            continue  # 跳过处理超出范围的站点

        matched_value = raster_data[row, col]


    matched_values = []
    stations_to_exclude = []

    # 匹配站点的坐标与栅格数据的坐标
    for i, (lat, lon) in enumerate(station_coords):
        row, col = src.index(lon, lat)
        matched_value = raster_data[row, col]

        # 剔除无效值
        if matched_value < 0:
            stations_to_exclude.append(i)
            continue
        if selected_stations.iloc[i]['corrected_erosion'] >= 32766 or np.isnan(selected_stations.iloc[i]['corrected_erosion']):
            stations_to_exclude.append(i)
        else:
            matched_values.append(matched_value)

    selected_stations = selected_stations.drop(selected_stations.index[stations_to_exclude])

    selected_stations['Matched_Values'] = matched_values
    print(selected_stations)

    # 计算相关系数、均方根误差（RMSE）、平均绝对误差（MAE）、偏差（Bias）
    correlation = abs(pearsonr(selected_stations['corrected_erosion'], selected_stations['Matched_Values'])[0])
    rmse = np.sqrt(mean_squared_error(selected_stations['corrected_erosion'], selected_stations['Matched_Values']))
    mae = mean_absolute_error(selected_stations['corrected_erosion'], selected_stations['Matched_Values'])

    sum_predicted = np.sum(selected_stations['Matched_Values'])
    sum_actual = np.sum(selected_stations['corrected_erosion'])
    bias = (sum_predicted / sum_actual) - 1

    print(f'File: {excel_file} and {tiff_file}')
    print(f'Correlation (R value): {correlation}')
    print(f'RMSE: {rmse}')
    print(f'MAE: {mae}')
    print(f"偏差（Bias）: {bias}")
    return selected_stations

# 获取多个Excel文件和对应的TIFF栅格数据路径列表
excel_files = glob.glob(r"C:\Users\Administrator\Desktop\站点数据\2024PRE\excel_outputs_year_erosion_correct\2024.xlsx")  # 替换为包含Excel文件的文件夹路径
tiff_files = glob.glob(r"D:\1_MXX_data\2024\GPM\day\侵蚀力计算_1km\all_result_修正后_year\2024.tif")  # 替换为包含TIFF文件的文件夹路径

# 在循环之前创建一个空的 DataFrame
all_matched_results = pd.DataFrame(columns=['StationId', 'Lat_daily', 'Lon_daily', 'corrected_erosion', 'Matched_Values'])
#all_matched_results = pd.DataFrame(columns=['StationId', 'Lat', 'Lon', 'erosion', 'Matched_Values'])

# 循环处理多个文件对
for excel_file, tiff_file in zip(excel_files, tiff_files):
    selected_stations = validate_accuracy(excel_file, tiff_file)
    all_matched_results = pd.concat([all_matched_results, selected_stations])

# 将整合后的结果保存为CSV文件
all_matched_results.to_csv(r'D:\1_MXX_data\2024\GPM\day\侵蚀力计算_1km\精度验证\修正后\2024_修正后.csv', index=False)

