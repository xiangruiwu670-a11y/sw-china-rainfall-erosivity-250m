library(terra)


alpha_values <- c(0.3101, 0.3101, 0.3101, 0.3101,
                  0.3937, 0.3937, 0.3937, 0.3937,
                  0.3937, 0.3101, 0.3101, 0.3101)

# 为向量元素赋予名称
names(alpha_values) <- as.character(1:12)

# 计算降雨侵蚀力的函数
calculate_erosion <- function(rainfall, month) {
  alpha <- alpha_values[as.character(month)]
  ifelse(rainfall >= 10, alpha * (rainfall ^ 1.7265), 0)
}

# 处理单个 tif 文件的函数
process_tif <- function(tif_file, output_folder) {
  # 读取栅格数据
  r <- rast(tif_file)
  
  # 提取日期信息
  filename <- basename(tif_file)
  date_str <- tools::file_path_sans_ext(filename)
  date <- as.Date(date_str, format = "%Y%m%d")
  if (is.na(date)) {
    warning(paste("无法解析日期：", date_str))
    return()
  }
  month <- as.numeric(format(date, "%m"))
  
  # 计算降雨侵蚀力
  erosion_raster <- app(r, function(x) calculate_erosion(x, month))
  
  # 设置输出文件路径
  #output_file <- file.path(output_folder, paste0(date_str))
  output_file <- file.path(output_folder, paste0(date_str, ".tif"))
  
  # 写入结果
  writeRaster(erosion_raster, output_file,overwrite = TRUE)
  message("处理完成：", output_file)
}

# 批量处理所有 tif 文件的函数
process_all_tifs <- function(input_folder, output_folder) {
  tif_files <- list.files(input_folder, pattern = "\\.tif$", full.names = TRUE)
  for (tif_file in tif_files) {
    process_tif(tif_file, output_folder)
  }
}

# 示例用法
input_tif_folder <- r"(F:\\原始数据\\GPM\\GPM_V07\\研究区\\YJQ_day\\2020)"  # 替换为您的输入文件夹路径
output_tif_folder <- r"(C:\\Users\\later\\Desktop\\GPM侵蚀力计算\\2020\\日侵蚀力)"  # 替换为您的输出文件夹路径
process_all_tifs(input_tif_folder, output_tif_folder)
