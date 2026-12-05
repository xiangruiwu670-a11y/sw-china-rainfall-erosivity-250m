import os

base_path = r"D:\1_MXX_data\2024\GPM\day\侵蚀力计算_1km"
folders = [
    "all_result",
    "all_result_year",
    "all_result_半月",
    "all_result_修正后",
    "all_result_修正后_year",
    "all_result_修正后_半月",
    "精度验证"
]

# 创建基础目录
os.makedirs(base_path, exist_ok=True)

# 创建所有子文件夹
for folder in folders:
    folder_path = os.path.join(base_path, folder)
    os.makedirs(folder_path, exist_ok=True)
    print(f"已创建: {folder_path}")

print("所有文件夹创建完成!")