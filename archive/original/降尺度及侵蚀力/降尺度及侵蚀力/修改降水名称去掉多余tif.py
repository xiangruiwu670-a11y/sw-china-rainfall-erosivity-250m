import os
import shutil


def fix_tif_filenames(source_dir, target_dir):
    """
    修复双.tif扩展名的文件，将文件复制到目标目录并修正文件名

    Parameters:
    source_dir: 源目录路径
    target_dir: 目标目录路径
    """
    # 创建目标目录（如果不存在）
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)

    # 计数器
    fixed_count = 0
    unchanged_count = 0

    # 遍历源目录中的所有文件
    for filename in os.listdir(source_dir):
        if filename.endswith('.tif'):
            source_path = os.path.join(source_dir, filename)

            # 检查是否是双.tif扩展名
            if filename.endswith('.tif.tif'):
                # 去除一个.tif扩展名
                new_filename = filename.replace('.tif.tif', '.tif')
                fixed_count += 1
                print(f"修复: {filename} -> {new_filename}")
            else:
                # 保持原文件名不变
                new_filename = filename
                unchanged_count += 1
                print(f"保持: {filename}")

            # 目标文件路径
            target_path = os.path.join(target_dir, new_filename)

            # 复制文件到目标目录
            shutil.copy2(source_path, target_path)

    print(f"\n处理完成！")
    print(f"修复的文件数量: {fixed_count}")
    print(f"未更改的文件数量: {unchanged_count}")
    print(f"总处理文件数量: {fixed_count + unchanged_count}")


# 使用示例
if __name__ == "__main__":
    source_directory = r"E:\数据处理2024\侵蚀力计算\GPM\final_day"
    target_directory = r"E:\数据处理2024\侵蚀力计算\YS"

    fix_tif_filenames(source_directory, target_directory)