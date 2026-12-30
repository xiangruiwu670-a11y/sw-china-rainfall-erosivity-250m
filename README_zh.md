# 2015—2024 年中国西南山地区 250 m 降雨侵蚀力数据集

配套论文 *A 250 m rainfall erosivity dataset for mountainous southwestern China from 2015 to 2024*

本仓库收录研究中的部分 Python 和 R 处理脚本。核心流程包括月降水向日尺度分配、栅格降雨侵蚀力计算与修正，以及站点参考值计算。环境因子处理、模型结果重建和精度评价脚本供分步使用。

## 按任务选择入口

| 已有数据 | 运行模块 | 主要输出 |
|---|---|---|
| 月降水及对应的粗网格逐日降水 | 03_daily | 分配后的日降水，mm |
| 已校正的 250 m 日降水 | 04_erosivity | 日、半月及年侵蚀力栅格 |
| 站点日降水记录及边界 | 05_stations | 逐日和年度站点侵蚀力表 |
| 同年站点年值及产品栅格 | 06_validation | 站点匹配表及评价指标 |

各目录可独立使用。已有校正日降水时直接从第 4 节开始。详细路径见 [脚本索引](FILES.md)。

## 运行准备

1. 以 README 所在目录作为工作目录，使用 UTF-8 编码。按 [依赖清单](requirements.txt) 配置 Python 3。涉及 arcpy 的脚本需在带 Spatial Analyst 的 ArcGIS Pro Python 环境中核对运行。R 脚本依赖 [terra](R_packages.txt)。依赖列表根据导入语句整理，列出的包未锁定版本。
2. 将输入数据的副本放入 data 目录。参照 FILES.md 修改各脚本中的相对路径、文件名、年份、站号及字段。示例年份统一为 2022。各步骤的目录需要手动衔接，先创建输出目录。部分程序会覆盖同名文件。
3. 输入和输出分目录存放。逐年处理时，每个目录只放一个年份、一个产品的文件。检查投影、像元大小、原点、行列数、范围及 NoData。粗网格以 0.1° IMERG 为基准，细网格以实际 250 m 参考栅格为基准。

## 1. 环境因子预处理

[01_inputs](01_inputs) 提供 NDVI 两期最大值合成、负值处理、最近邻重采样和栅格转表程序。合成前确认每对文件属于同一目标月。若 NoData 编码为负数，先区分缺失像元与有效负值。另行准备地形、风向及其修正因子。

## 2. NDVI 滞后与月降水重建

### 2.1 确定滞后期

全年划分为1—3月、4—9月和10—12月三个时段，分别采用3、6和3个月的降水序列进行NDVI滞后分析。`lag_select.py` 提供了滞后期识别的示例代码，使用时可根据不同分析时段调整输入数据范围及相应计算参数。

[01_lag](01_lag) 包含以下三个分步程序。以三个月时段为例，输入格式如下。处理4—9月时，需将降水列数和相关计算窗口均调整为6个月，并准备连续9个月的NDVI，以覆盖最长3个月的滞后。

1. lag_select.py 读取 data/lag/csv 中的 CSV。每行对应一个像元，前三列为连续三个月降水，其后按时间排列至少六个月 NDVI，首月与降水首月对齐。不要把坐标放在这些列之前。程序比较降水与向后移动 0、1、2、3 个月的 NDVI 的 Pearson 相关系数，按绝对值最大选择 Max t，结果写入 data/lag/scores。并列取最早的偏移。原程序在 NDVI 仅有四或五列时会补零，运行前应检查数据完整性。
2. 按原像元顺序将 NDVI 月序列与 Max t 合并为 data/lag/merged.xlsx。只保留逐月 NDVI 列和末列 Max t（如 r(1)）。lag_table.py 按偏移量前移数据列，生成 shifted.xlsx。只提取目标月列，末尾辅助月份不能作为替换结果。
3. 在 GIS 中按像元位置将 Max t 转为整数月数并生成与 250 m NDVI 对齐的 data/lag/lag.tif。将每月一幅、以 YYYYMM 开头的 .tif 放入 data/lag/ndvi。修改 lag_grid.py 首行的目标年和起止月，逐阶段更换滞后栅格。结果写入 data/lag/grid。滞后 0 保留当月值，滞后 1 表示 3 月降水对应 4 月 NDVI。缺少替换月份时原逻辑保留当月值，应预先核对跨年输入，尤其是 2025 年 1—3 月。

### 2.2 MGWR 软件拟合与空间重建

将 0.1° 降水及环境因子按位置转为表格，分别构建同期 NDVI 和滞后 NDVI 两套输入表。在 MGWR 软件中分别拟合模型，导出局部回归系数及残差。模型拟合在仓库外完成。用反距离权重法（IDW）将系数及残差插值至目标网格，再结合 250 m 环境因子重建月降水。

[02_monthly](02_monthly) 从已拟合的 MGWR 系数和残差 CSV 开始。先用 interpolate_coefficients.py 插值，再按月份整理系数及因子，运行 monthly_rainfall.py 计算截距、各系数与因子乘积之和及残差。用 fill_and_mask.py 将负值设为空值，以 10 × 10 像元邻域均值填补后提取掩膜。

分别处理同期和滞后 NDVI 两套结果。逐月记录采用的方案及选择依据。validate_rainfall.py 是站点与栅格的比对工具，当前使用日降水字段 PRE_Time_2020，不能直接替代逐月模型筛选。插值脚本中的 0.002080995 为原参数，需核对坐标单位及网格对齐。

## 3. 日降水分配

在 [03_daily](03_daily) 中依次运行 daily_fraction.py、resample_fraction.py、daily_rainfall.py 和 fill_edges.py。按文件名前六位 YYYYMM 匹配年月。月总量文件名以 Monthly_Rainfall.tif 结尾，逐日比例文件以 _Percentage.tif 结尾。先完成必要的掩膜提取，再将比例重采样至目标网格并乘以所选月降水量。边缘填补采用 15 × 15 像元邻域均值。

原占比脚本在分母为零处写入零。若目标月降水为正但比例和为零，需单独核查。分别校正前，检查逐日之和是否等于对应月值。后续侵蚀力计算使用已完成站点校正的日降水。

## 4. 栅格降雨侵蚀力

在 [04_erosivity](04_erosivity) 中，输入为以 YYYYMMDD.tif 命名的日降水栅格，单位为 mm。准备好输入后，可在仓库根目录分步运行以下命令。

~~~text
Rscript 04_erosivity/daily_erosivity.R
Rscript 04_erosivity/half_month.R
python 04_erosivity/annual_sum.py
Rscript 04_erosivity/correct_raster.R
~~~

日降水小于 10 mm 时日侵蚀力为 0，否则按 α × P^1.7265 计算。5—9 月 α 为 0.3937，其他月份为 0.3101。每月 1—15 日为上半月，16 日至月末为下半月。半月文件末尾 01、02 为期次。年度求和前检查是否恰有 24 期。

日修正值为 0.8552 × 日值 + 478.62 × 日值 / 年值。该公式仅适用于年值大于零的像元。当前脚本对零年值可能产生 NaN，不应将其自动当作有效零值。修正后将 half_month.R 的输入改为 data/grid/corrected，另设半月和年输出目录，再次运行半月与年度汇总。论文中的月产品由修正后的日值按自然月累加。仓库的年度求和脚本会累加目录内全部 TIFF，不会自动分月。

## 5. 站点参考值

[05_stations](05_stations) 依次运行 split_dates.py、station_erosivity.py、annual_raw.py、correct_station.py 和 annual_corrected.py。输入表需包含 Year、Mon、Day、StationId、Lon、Lat 和 PRE_Time_2020。按日期分表，筛选研究区内站点并计算日侵蚀力，按站号汇总年值，再修正日值并重新汇总。检查站号唯一性、缺测日期及年值为零的站点。

## 6. 精度验证

[06_validation](06_validation) 中 validate_raw.py 读取 erosion、Lon 和 Lat，validate_corrected.py 读取 corrected_erosion、Lon_daily 和 Lat_daily。按相同年份、站点和网格配对后再比较。验证脚本按预设站号筛选并报告 Pearson 相关系数的绝对值 |r|。按文件列表配对前须逐项核对日期。结果须按实际统计定义报告。


## 产品命名与结果检查

| 时间尺度 | GeoTIFF 文件名 | 2015—2024 年完整期数 |
|---|---|---:|
| 日 | YYYYMMDD.tif | 3653 |
| 半月 | YYYYMM01.tif、YYYYMM02.tif | 240 |
| 月 | YYYYMM.tif | 120 |
| 年 | YYYY.tif | 10 |

日和半月产品分目录存放，避免同名覆盖。检查三个闰日及年末跨年输入。对有效像元分别汇总修正后的日、半月和月值，与对应年值比较。站点表以站号和日期为联合键，汇总前检查缺日与重复记录。
