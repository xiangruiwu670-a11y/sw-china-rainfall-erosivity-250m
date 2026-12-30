# Script index

A and B identify the original preprocessing and erosivity folders. Original filenames are retained for reference.

| Script | Source | Original name |
|---|---|---|
| [ndvi_monthly.py](01_inputs/ndvi_monthly.py) | A | NDVI to month.py |
| [ndvi_clean.py](01_inputs/ndvi_clean.py) | A | NDVI错误值处理2.py |
| [align_predictors.py](01_inputs/align_predictors.py) | A | 因子重采样2.py |
| [grid_to_table.py](01_inputs/grid_to_table.py) | A | 栅格转excel.py |
| [interpolate_coefficients.py](02_monthly/interpolate_coefficients.py) | A | CSV的IDW插值.py |
| [monthly_rainfall.py](02_monthly/monthly_rainfall.py) | A | 降尺度结果计算-栅格计算器.py |
| [fill_and_mask.py](02_monthly/fill_and_mask.py) | A | 降尺度结果计算-栅格计算器2.py |
| [validate_rainfall.py](02_monthly/validate_rainfall.py) | A | 降尺度精度评价.py |
| [daily_fraction.py](03_daily/daily_fraction.py) | A | 计算逐日降占比.py |
| [resample_fraction.py](03_daily/resample_fraction.py) | A | 重采样-双线性内插.py |
| [daily_rainfall.py](03_daily/daily_rainfall.py) | A | 降尺度日数据.py |
| [fill_edges.py](03_daily/fill_edges.py) | A | 日数据弥补边缘值.py |
| [daily_erosivity.R](04_erosivity/daily_erosivity.R) | A | 殷水清模型.R |
| [half_month.R](04_erosivity/half_month.R) | A | 逐日侵蚀累积为半月.R |
| [annual_sum.py](04_erosivity/annual_sum.py) | A | 栅格求和1.py |
| [correct_raster.R](04_erosivity/correct_raster.R) | A | 侵蚀力修正.R |
| [split_dates.py](05_stations/split_dates.py) | B | 站点月excel分解到日.py |
| [station_erosivity.py](05_stations/station_erosivity.py) | B | 谢云计算站点降雨侵蚀力1.py |
| [annual_raw.py](05_stations/annual_raw.py) | B | 站点逐日R累加到年_erosion.py |
| [correct_station.py](05_stations/correct_station.py) | B | 站点侵蚀力修正.py |
| [annual_corrected.py](05_stations/annual_corrected.py) | B | 站点逐日R累加到年_correct.py |
| [validate_raw.py](06_validation/validate_raw.py) | B | 研究区侵蚀力精度验证.py |
| [validate_corrected.py](06_validation/validate_corrected.py) | B | 研究区侵蚀力精度验证_修正后.py |

## Example paths

Paths appear in script order. Check inputs and outputs before each run.

| Script | Example paths |
|---|---|
| ndvi_monthly.py | `data/ndvi_monthly/input_folder`、`data/ndvi_monthly/output_folder` |
| ndvi_clean.py | `data/ndvi_clean/input_folder`、`data/ndvi_clean/output_folder` |
| align_predictors.py | `data/align_predictors/dem_folder`、`data/align_predictors/gpm_file/2022.tif`、`data/align_predictors/output_dem_folder` |
| grid_to_table.py | `data/grid_to_table/tiff_folder`、`data/grid_to_table/output_excel_folder` |
| interpolate_coefficients.py | `data/interpolate_coefficients/csv_folder`、`data/interpolate_coefficients/output_folder`、`data/interpolate_coefficients/shp_file/2022.shp` |
| monthly_rainfall.py | `data/monthly_rainfall/beta_root_folder`、`data/monthly_rainfall/other_data_root_folder`、`data/monthly_rainfall/result_folder` |
| fill_and_mask.py | `data/fill_and_mask/input_folder`、`data/fill_and_mask/vector_shp/2022.shp`、`data/fill_and_mask/output_folder` |
| validate_rainfall.py | `data/validate_rainfall/excel_files/*.xlsx`、`data/validate_rainfall/tiff_files/*.tif`、`data/validate_rainfall/output/result.csv` |
| daily_fraction.py | `data/daily_fraction/daily_data_folder`、`data/daily_fraction/monthly_data_folder`、`data/daily_fraction/output_folder` |
| resample_fraction.py | `data/resample_fraction/input_folder`、`data/resample_fraction/output_folder`、`data/resample_fraction/target_raster/2022.tif` |
| daily_rainfall.py | `data/daily_rainfall/daily_data_folder`、`data/daily_rainfall/monthly_data_folder`、`data/daily_rainfall/output_folder`、`data/daily_rainfall/input_folder` |
| fill_edges.py | `data/fill_edges/input_folder`、`data/fill_edges/output_folder` |
| daily_erosivity.R | `data/grid/rain`、`data/grid/raw` |
| half_month.R | `data/grid/raw`、`data/grid/half` |
| annual_sum.py | `data/grid/half`、`data/grid/annual` |
| correct_raster.R | `data/grid/raw`、`data/grid/annual/2022.tif`、`data/grid/corrected` |
| split_dates.py | `data/stations/monthly`、`data/stations/by_date` |
| station_erosivity.py | `data/stations/by_date`、`data/stations/daily`、`data/stations/boundary/area.shp` |
| annual_raw.py | `data/stations/daily`、`data/stations/annual/2022.xlsx` |
| correct_station.py | `data/stations/daily`、`data/stations/annual/2022.xlsx`、`data/stations/corrected` |
| annual_corrected.py | `data/stations/corrected`、`data/stations/annual_corrected/2022.xlsx` |
| validate_raw.py | `data/validate_raw/excel_files/2022.xlsx`、`data/validate_raw/tiff_files/2022.tif`、`data/validate_raw/output/result.csv` |
| validate_corrected.py | `data/validate_corrected/excel_files/2022.xlsx`、`data/validate_corrected/tiff_files/2022.tif`、`data/validate_corrected/output/result.csv` |

## NDVI scripts (see README section 2.1)

- [01_lag/lag_grid.py](01_lag/lag_grid.py) — NDVI滞后3(1).py
- [01_lag/lag_select.py](01_lag/lag_select.py) — NDVI滞后1.py
- [01_lag/lag_table.py](01_lag/lag_table.py) — NDVI滞后2(1).py