import pandas as pd
import os
import glob


def split_excel_to_daily(input_folder, output_folder):
    """
    将月份Excel文件分解为日数据

    Parameters:
    input_folder: 输入文件夹路径（包含12个月份Excel文件）
    output_folder: 输出文件夹路径（用于保存日数据文件）
    """

    # 创建输出文件夹
    os.makedirs(output_folder, exist_ok=True)

    # 获取所有Excel文件
    excel_files = glob.glob(os.path.join(input_folder, "*.xlsx"))

    # 如果没有找到xlsx文件，尝试xls文件
    if not excel_files:
        excel_files = glob.glob(os.path.join(input_folder, "*.xls"))

    print(f"找到 {len(excel_files)} 个Excel文件")

    # 处理每个Excel文件
    for excel_file in excel_files:
        try:
            # 读取Excel文件
            df = pd.read_excel(excel_file)
            print(f"正在处理文件: {os.path.basename(excel_file)}，数据量: {len(df)} 行")

            # 检查必要的列是否存在
            required_columns = ['Year', 'Mon', 'Day']
            if not all(col in df.columns for col in required_columns):
                print(f"文件 {excel_file} 缺少必要的列，跳过处理")
                continue

            # 按日期分组
            grouped = df.groupby(['Year', 'Mon', 'Day'])

            # 为每个日期创建单独的文件
            for (year, month, day), day_data in grouped:
                # 创建文件名：YYYYMMDD.xlsx
                filename = f"{year}{month:02d}{day:02d}.xlsx"
                output_path = os.path.join(output_folder, filename)

                # 保存日数据
                day_data.to_excel(output_path, index=False)

            print(f"文件 {os.path.basename(excel_file)} 处理完成，生成 {len(grouped)} 个日文件")

        except Exception as e:
            print(f"处理文件 {excel_file} 时出错: {str(e)}")
            continue


# 使用示例
input_folder = r"E:\站点数据\2015PRE\excel_outputs"
output_folder = r"E:\站点数据\2015PRE\excel_outputs_day"

split_excel_to_daily(input_folder, output_folder)

print("所有文件处理完成！")