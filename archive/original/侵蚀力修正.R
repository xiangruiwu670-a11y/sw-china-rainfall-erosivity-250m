library(terra)

# 输入文件夹路径
input_folder <- r"(C:\Users\later\Desktop\GPM侵蚀力计算\2020\日侵蚀力)"  # 每日 TIF 文件所在路径
total_erosion_tif <- r"(C:\Users\later\Desktop\GPM侵蚀力计算\2020\年侵蚀力\2020.tif)"  # 总侵蚀 TIF 文件路径
output_folder <- r"(C:\Users\later\Desktop\GPM侵蚀力计算\2020\校正日侵蚀力)"  # 输出文件路径

# 确保输出文件夹存在
if (!dir.exists(output_folder)) {
  dir.create(output_folder, recursive = TRUE)
}

# 读取总侵蚀 TIF 数据
total_erosion_raster <- rast(total_erosion_tif)
total_erosion_data <- values(total_erosion_raster)
total_nodata <- NAflag(total_erosion_raster)

# 获取输入文件夹中的所有 TIF 文件
tif_files <- list.files(input_folder, pattern = "\\.tif$", full.names = TRUE)

# 遍历每日 TIF 文件并应用修正公式
for (tif_file in tif_files) {
  # 读取每日 TIF 数据
  daily_raster <- rast(tif_file)
  daily_data <- values(daily_raster)
  daily_nodata <- NAflag(daily_raster)
  
  # 创建掩膜，用于处理无效值
  mask <- is.na(daily_data) | is.na(total_erosion_data)
  
  # 应用修正公式：yi = 0.8552 * xi + 478.62 * (xi / x)
  corrected_data <- rep(NA_real_, length(daily_data))
  corrected_data[!mask] <- 0.8552 * daily_data[!mask] + 478.62 * (daily_data[!mask] / total_erosion_data[!mask])
  
  # 创建修正后的栅格对象
  corrected_raster <- setValues(daily_raster, corrected_data)
  
  # 设置无效值
  NAflag(corrected_raster) <- daily_nodata
  
  # 构建输出文件路径
  output_path <- file.path(output_folder, basename(tif_file))
  
  # 保存修正后的 TIF 文件
  writeRaster(corrected_raster, output_path, overwrite = TRUE)
  
  cat("文件", basename(tif_file), "修正完成，保存至", output_path, "\n")
}
