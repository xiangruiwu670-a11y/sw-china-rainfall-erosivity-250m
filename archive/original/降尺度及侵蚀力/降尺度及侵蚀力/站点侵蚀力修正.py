import os
import pandas as pd

# 文件夹路径设置
daily_folder = r"E:\站点数据\2015PRE\excel_outputs_day_erosion"  # 存放每日数据文件的文件夹路径
annual_file = r"E:\站点数据\2015PRE\excel_outputs_year_erosion\2015.xlsx"  # 年度数据文件路径
output_folder = r"E:\站点数据\2015PRE\excel_outputs_day_erosion_correct"  # 修正后数据存放的文件夹路径

# 确保输出文件夹存在
os.makedirs(output_folder, exist_ok=True)

# 读取年度总降雨侵蚀数据
annual_data = pd.read_excel(annual_file)

# 检查年度数据的关键列
assert "StationId" in annual_data.columns, "年度数据缺少StationId列"
assert "erosion" in annual_data.columns, "年度数据缺少erosion列"

# 遍历每日文件并修正
for filename in os.listdir(daily_folder):
    if filename.endswith(".xlsx"):
        # 读取每日数据
        daily_path = os.path.join(daily_folder, filename)
        daily_data = pd.read_excel(daily_path)

        # 检查每日数据的关键列
        assert "StationId" in daily_data.columns, f"{filename} 缺少StationId列"
        assert "erosion" in daily_data.columns, f"{filename} 缺少erosion列"

        # 按StationId合并年度数据
        merged_data = pd.merge(daily_data, annual_data, on="StationId", suffixes=("_daily", "_annual"))

        # 应用修正公式
        merged_data["corrected_erosion"] = (
            0.8552 * merged_data["erosion_daily"] +
            478.62 * (merged_data["erosion_daily"] / merged_data["erosion_annual"])
        )

        # 保存修正后的数据
        output_path = os.path.join(output_folder, filename)  # 修正后的数据与原文件同名保存
        merged_data.to_excel(output_path, index=False)
        print(f"{filename} 已修正并保存到 {output_path}")

print("所有每日数据已修正完成。")
