import os
import pandas as pd
import numpy as np
import datetime
import geopandas as gpd
from shapely.geometry import Point

# 定义α值的字典
alpha_values = {
    1: 0.3101, 2: 0.3101, 3: 0.3101, 4: 0.3101, 5: 0.3937,
    6: 0.3937, 7: 0.3937, 8: 0.3937, 9: 0.3937, 10: 0.3101,
    11: 0.3101, 12: 0.3101
}

# 打开Excel文件并获取数据
def open_excel(excel_file):
    df = pd.read_excel(excel_file)  # 假设数据在第一个工作表中
    return df

# 计算降雨侵蚀力
def calculate_erosion(rainfall, month):
    alpha = alpha_values[month]
    if rainfall > 9999:  # 检查异常值
        return np.nan
    elif rainfall >= 10:  # 侵蚀性降雨阈值设置为10mm
        return alpha * (rainfall ** 1.7265)
    else:
        return 0

# 根据矢量边框筛选站点
def filter_by_boundary(df, boundary_gdf):
    # 假设经纬度列名分别为'longitude'和'latitude'
    geometry = [Point(xy) for xy in zip(df['Lon'], df['Lat'])]
    gdf = gpd.GeoDataFrame(df, geometry=geometry)
    filtered_gdf = gpd.sjoin(gdf, boundary_gdf, how='inner', predicate='within')
    return filtered_gdf.drop(columns='index_right')

# 处理单个Excel文件
def process_excel(excel_file, output_folder, boundary_gdf):
    df = open_excel(excel_file)
    if df is None:
        print("无法打开文件:", excel_file)
        return

    # 获取日期信息
    date_str = os.path.basename(excel_file).split('.')[0]  # 文件名形如'20170101.xlsx'
    date = datetime.datetime.strptime(date_str, '%Y%m%d')
    month = date.month

    # 计算降雨侵蚀力
    df['erosion'] = df['PRE_Time_2020'].apply(lambda x: calculate_erosion(x, month))

    # 根据矢量边框筛选站点
    filtered_df = filter_by_boundary(df, boundary_gdf)

    # 输出为Excel文件
    output_excel_file = os.path.join(output_folder, date_str + ".xlsx")
    filtered_df.to_excel(output_excel_file, index=False)

    print("处理完成:", output_excel_file)

# 处理所有Excel文件
def process_all_excel(excel_folder, output_folder, boundary_gdf):
    excel_files = [os.path.join(excel_folder, f) for f in os.listdir(excel_folder) if f.endswith('.xlsx')]
    for excel_file in excel_files:
        process_excel(excel_file, output_folder, boundary_gdf)

# 示例用法
input_excel_folder = r'E:\站点数据\2015PRE\excel_outputs_day'  # 替换为你的Excel文件所在文件夹路径
output_excel_folder = r'E:\站点数据\2015PRE\excel_outputs_day_erosion'  # 替换为你想要保存输出Excel文件的文件夹路径

# 读取矢量边框
boundary_shapefile = r"C:\Users\later\Desktop\boundary_wgs84\boundary_wgs84.shp"  # 替换为你的矢量边框文件路径
boundary_gdf = gpd.read_file(boundary_shapefile)

process_all_excel(input_excel_folder, output_excel_folder, boundary_gdf)
