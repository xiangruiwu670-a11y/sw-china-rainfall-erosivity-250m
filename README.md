# A 250 m rainfall erosivity dataset for mountainous southwestern China from 2015 to 2024

[GitHub repository](https://github.com/xiangruiwu670-a11y/sw-china-rainfall-erosivity-250m) · [中文版](README_zh.md) · [Script index](FILES.md)

This repository contains selected Python and R scripts for the accompanying study. They disaggregate monthly rainfall into daily estimates, calculate and correct gridded rainfall erosivity, and derive station reference values. Additional scripts prepare environmental predictors, reconstruct monthly rainfall from model outputs and evaluate estimates.

## Where to start

| Available inputs | Directory | Main outputs |
|---|---|---|
| Monthly rainfall and corresponding coarse-grid daily rainfall | [03_daily](03_daily) | Daily rainfall in mm |
| Corrected daily rainfall at 250 m | [04_erosivity](04_erosivity) | Daily, half-monthly and annual erosivity rasters |
| Daily station records and study boundary | [05_stations](05_stations) | Daily and annual station tables |
| Annual station estimates and rasters for the same year | [06_validation](06_validation) | Matched observations and evaluation metrics |

Start at Section 4 if you already have corrected daily rainfall. Each module can run separately once its inputs are available.

## Setup

1. Run scripts from the repository root with UTF-8 encoding. See [Python dependencies](requirements.txt) and [R packages](R_packages.txt). Scripts importing `arcpy` require an ArcGIS Pro Python environment with Spatial Analyst. R scripts use `terra`. The lists reflect package imports and do not pin versions.
2. Work on copies under `data/`. Review the example paths in [FILES.md](FILES.md). Set filenames, years, station IDs and field names in each script. The examples use 2022. Create output directories and point each subsequent step to its inputs. Some scripts overwrite files.
3. Separate inputs from outputs. For annual aggregation, keep only one year and product in each folder. Check the coordinate reference system, resolution, origin, dimensions, extent and NoData values against the 0.1° IMERG grid or the 250 m reference raster, as appropriate.

## 1. Prepare environmental predictors

[01_inputs](01_inputs) contains scripts for maximum-value compositing of paired normalized difference vegetation index (NDVI) images, processing negative values, nearest-neighbour resampling and raster-to-table conversion. Check that both images belong to the same month. Distinguish negative NoData codes from valid negative observations before processing. Prepare terrain, wind direction and their correction factors separately.

## 2. NDVI lags and monthly rainfall reconstruction

### 2.1 Identify the NDVI lag

We divided each year into January–March, April–September and October–December. We used precipitation series of 3, 6 and 3 months, respectively, to analyse NDVI lags. The example script `lag_select.py` illustrates how to identify the lag. Adjust the input column ranges and calculation parameters for each period.

The three scripts in [01_lag](01_lag) perform the following steps.

1. **Select the lag.** Place CSV files in `data/lag/csv`, with one row per grid cell. In the three-month example, the first three columns contain monthly precipitation, followed by at least six monthly NDVI values starting in the same month. Keep coordinates separate. For April–September, adjust the code to use six precipitation columns, a six-month correlation window and nine NDVI months to cover lags through three months. Check completeness before running. The example pads short NDVI windows with zeros when only four or five months are supplied. The script compares Pearson correlations at lags of 0–3 months and records the lag with the largest absolute correlation in `Max t`. Ties favour the shortest lag. Results go to `data/lag/scores`.
2. **Shift the table.** Preserve cell order and combine the monthly NDVI columns with `Max t` as the last column, using labels such as `r(1)`. Save this as `data/lag/merged.xlsx`. Run `lag_table.py` to create `data/lag/shifted.xlsx`. Retain only the target months, excluding the extra months used for shifting.
3. **Shift the grid.** In GIS, map the integer lag in months to each cell and align `data/lag/lag.tif` with the 250 m NDVI grid. Place one TIFF per month in `data/lag/ndvi`, with filenames beginning with `YYYYMM`. Set the target year and month range at the top of `lag_grid.py` and supply the appropriate lag raster for each period. Outputs go to `data/lag/grid`. Lag 0 retains the current month. Lag 1 pairs March rainfall with April NDVI. Missing replacement files leave the original values in place. Check cross-year inputs, particularly January–March 2025.

### 2.2 Fit MGWR and reconstruct monthly rainfall

Convert 0.1° precipitation and environmental rasters into spatially matched tables. Prepare one set with concurrent NDVI and another with lagged NDVI. Fit both models separately in the MGWR software outside this repository. Export the local coefficients and residuals as CSV files.

In [02_monthly](02_monthly), run `interpolate_coefficients.py` to interpolate coefficients and residuals by inverse distance weighting. Check that the original cell-size setting of `0.002080995` matches the coordinate units and target grid. Organize coefficients and 250 m predictors by month. Run `monthly_rainfall.py` to sum the intercept, the coefficient–predictor products and the residual. Run `fill_and_mask.py` to set negative estimates to NoData, fill gaps using a 10 × 10 cell neighbourhood mean and apply the mask.

Process both NDVI configurations and record the monthly choice and selection criterion. The station comparison script `validate_rainfall.py` uses the daily field `PRE_Time_2020`. Monthly model selection is a separate step.

## 3. Disaggregate monthly rainfall

Run `daily_fraction.py`, `resample_fraction.py`, `daily_rainfall.py` and `fill_edges.py` in [03_daily](03_daily), in that order. Match files by the initial `YYYYMM`. Monthly totals end in `Monthly_Rainfall.tif` and daily fractions in `_Percentage.tif`. Apply the required mask before resampling the fractions to the target grid. Multiply each fraction by the selected monthly rainfall. Edge filling uses a 15 × 15 cell neighbourhood mean.

The fraction script writes zero when the denominator is zero. Flag cells with positive target rainfall but zero total weight. Before separate corrections, check that daily estimates sum to the monthly total. Section 4 requires station-corrected daily rainfall.

## 4. Calculate gridded rainfall erosivity

Supply daily rainfall in mm as `YYYYMMDD.tif`. Run these commands from the repository root after configuring [04_erosivity](04_erosivity).

~~~sh
Rscript 04_erosivity/daily_erosivity.R
Rscript 04_erosivity/half_month.R
python 04_erosivity/annual_sum.py
Rscript 04_erosivity/correct_raster.R
~~~

For daily rainfall P below 10 mm, daily erosivity is zero. Otherwise it is `α × P^1.7265`, with α = 0.3937 from May through September and 0.3101 in other months. Days 1–15 form the first half of the month and day 16 through the last day form the second. Check for 24 periods before summing a year.

For an uncorrected daily value x and positive annual total X, the corrected value is `0.8552 × x + 478.62 × x / X`. Zero annual totals can produce NaN. Do not automatically interpret these as valid zeros.

Point `half_month.R` to `data/grid/corrected` and rerun half-monthly and annual aggregation in separate output directories. The study summed corrected daily values by calendar month for the monthly product. The annual script sums all TIFFs in its input directory without grouping by month.

## 5. Derive station reference values

In [05_stations](05_stations), run `split_dates.py`, `station_erosivity.py`, `annual_raw.py`, `correct_station.py` and `annual_corrected.py` in order. Required fields are `Year`, `Mon`, `Day`, `StationId`, `Lon`, `Lat` and `PRE_Time_2020`. Split records by date, select stations inside the boundary, calculate daily erosivity and sum by station and year. Correct the daily values and aggregate again. Check station identifiers, missing dates and zero annual totals.

## 6. Evaluate the estimates

In [06_validation](06_validation), `validate_raw.py` reads `erosion`, `Lon` and `Lat`. The corrected version, `validate_corrected.py`, reads `corrected_erosion`, `Lon_daily` and `Lat_daily`. Match years, stations and grids. Confirm the dates in each file pair before processing. The scripts filter by preset station IDs and report the absolute value of Pearson’s correlation coefficient, |r|. Label this statistic accordingly.

## Product filenames and checks

| Interval | GeoTIFF filename | Periods in 2015–2024 |
|---|---|---:|
| Daily | YYYYMMDD.tif | 3,653 |
| Half-monthly | YYYYMM01.tif or YYYYMM02.tif | 240 |
| Monthly | YYYYMM.tif | 120 |
| Annual | YYYY.tif | 10 |

Keep daily and half-monthly products in separate folders because their names overlap. Check the leap days in 2016, 2020 and 2024 and the inputs spanning calendar years. Compare annual values against separate sums of corrected daily, half-monthly and monthly values at valid cells. Check station–date pairs for gaps and duplicates before aggregation.
