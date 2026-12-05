import pandas as pd
import os

# 设置存储Excel文件的路径
folder_path = r"E:\站点数据\2015PRE\excel_outputs_day_erosion_correct"  # 修改为你的Excel文件所在文件夹路径

# 创建一个空的DataFrame来存储所有站点的年侵蚀数据
annual_erosion_data = pd.DataFrame()

# 遍历文件夹中的所有Excel文件
for filename in os.listdir(folder_path):
    if filename.endswith(".xlsx"):  # 如果文件是Excel文件
        file_path = os.path.join(folder_path, filename)

        # 读取当前Excel文件
        df = pd.read_excel(file_path)

        # 确保列名正确
        if 'StationId' in df.columns and 'corrected_erosion' in df.columns:
            # 按照 StationId 累加 erosion 值
            daily_sum = df.groupby('StationId', as_index=False)['corrected_erosion'].sum()

            # 提取第一个出现的经纬度信息（只保留 StationId 第一行的经纬度）
            first_lon_lat = df[['StationId', 'Lon_daily', 'Lat_daily']].drop_duplicates(subset='StationId')

            # 将累加结果与经纬度合并
            daily_sum = pd.merge(daily_sum, first_lon_lat, on='StationId', how='left')

            # 将结果添加到总的 DataFrame
            annual_erosion_data = pd.concat([annual_erosion_data, daily_sum])

# 对所有文件的结果再按 StationId 累加（跨文件）
final_annual_erosion = annual_erosion_data.groupby('StationId', as_index=False).agg(
    {
        'corrected_erosion': 'sum',  # 累加侵蚀力
        'Lon_daily': 'first',    # 保留第一个出现的经度
        'Lat_daily': 'first'     # 保留第一个出现的纬度
    }
)

# 输出最终的结果到新的Excel文件
output_file = r"E:\站点数据\2015PRE\excel_outputs_year_erosion_correct\2015.xlsx"
final_annual_erosion.to_excel(output_file, index=False)

print(f"年侵蚀数据已保存到 {output_file}")
