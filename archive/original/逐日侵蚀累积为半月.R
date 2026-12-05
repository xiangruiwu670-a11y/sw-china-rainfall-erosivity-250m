library(terra)

accumulate_daily_to_half_monthly <- function(input_folder, output_folder, year) {
  # 获取所有 .tif 文件
  tif_files <- list.files(input_folder, pattern = "\\.tif$", full.names = TRUE)
  
  # 提取文件名并获取日期信息
  file_dates <- basename(tif_files)
  file_dates <- sub("\\.tif$", "", file_dates)
  dates <- as.Date(file_dates, format = "%Y%m%d")
  
  # 创建一个数据框，包含文件路径和对应的日期信息
  file_info <- data.frame(
    path = tif_files,
    date = dates,
    year = as.integer(format(dates, "%Y")),
    month = as.integer(format(dates, "%m")),
    day = as.integer(format(dates, "%d")),
    stringsAsFactors = FALSE
  )
  
  # 过滤指定年份的数据
  file_info <- subset(file_info, year == year)
  
  # 遍历每个月
  for (m in 1:12) {
    # 获取当前月份的数据
    month_data <- subset(file_info, month == m)
    
    # 如果当前月份没有数据，跳过
    if (nrow(month_data) == 0) next
    
    # 按日期排序
    month_data <- month_data[order(month_data$date), ]
    
    # 分割为前半月和后半月
    first_half <- subset(month_data, day <= 15)
    second_half <- subset(month_data, day > 15)
    
    # 读取并累加前半月的数据
    if (nrow(first_half) > 0) {
      rasters_first <- lapply(first_half$path, rast)
      sum_first <- Reduce(`+`, rasters_first)
      
      # 设置输出文件路径
      output_path_first <- file.path(output_folder, sprintf("%d%02d01.tif", year, m))
      
      # 写入前半月的累加结果
      writeRaster(sum_first, filename = output_path_first, overwrite = TRUE)
      
      cat("前半月数据已保存至：", output_path_first, "\n")
    }
    
    # 读取并累加后半月的数据
    if (nrow(second_half) > 0) {
      rasters_second <- lapply(second_half$path, rast)
      sum_second <- Reduce(`+`, rasters_second)
      
      # 设置输出文件路径
      output_path_second <- file.path(output_folder, sprintf("%d%02d02.tif", year, m))
      
      # 写入后半月的累加结果
      writeRaster(sum_second, filename = output_path_second, overwrite = TRUE)
      
      cat("后半月数据已保存至：", output_path_second, "\n")
    }
  }
}
input_folder <- r"(G:\西南高山峡谷专题\数据提交\LSTM\殷水清降雨侵蚀力1km\日降雨侵蚀力\2021)"
output_folder <- r"(G:\西南高山峡谷专题\数据提交\LSTM\殷水清降雨侵蚀力1km\半月降雨侵蚀力\2021)"
year <- 2020

accumulate_daily_to_half_monthly(input_folder, output_folder, year)
