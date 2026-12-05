# Rainfall erosivity in mountainous southwestern China (2015–2024)

Selected processing scripts associated with the 250 m rainfall erosivity dataset for mountainous southwestern China. The dataset provides daily, half-monthly, monthly and annual estimates for 2015–2024.

**Dataset:** [National Tibetan Plateau / Third Pole Environment Data Center](https://doi.org/10.11888/Atmos.tpdc.303471).

## Scope

These seven scripts cover rainfall temporal disaggregation, raster erosivity correction and half-monthly aggregation, and station-based erosivity estimation and correction. They are individual processing components. Monthly downscaled rainfall and uncorrected daily and annual erosivity rasters are required inputs prepared separately; the repository does not contain the complete spatial downscaling and dataset production workflow.

## Scripts and inputs/outputs

| Script | Function | Required inputs → Outputs |
|---|---|---|
| [`compute_daily_rainfall_fractions.py`](compute_daily_rainfall_fractions.py) | Calculate each day's fraction of monthly rainfall. | Original IMERG daily and monthly GeoTIFFs → daily fraction GeoTIFFs. |
| [`reconstruct_daily_rainfall.py`](reconstruct_daily_rainfall.py) | Multiply daily fractions by downscaled monthly rainfall to reconstruct daily rainfall. | Daily fraction and downscaled monthly GeoTIFFs → daily rainfall GeoTIFFs. |
| [`correct_raster_erosivity.R`](correct_raster_erosivity.R) | Distribute an annual regression correction among days in proportion to uncorrected daily erosivity. | Uncorrected daily erosivity rasters and their annual total → corrected daily rasters. |
| [`aggregate_half_monthly_erosivity.R`](aggregate_half_monthly_erosivity.R) | Sum daily erosivity for days 1–15 and 16–month-end. | Daily erosivity GeoTIFFs for one year → half-monthly totals. |
| [`calculate_station_daily_erosivity.py`](calculate_station_daily_erosivity.py) | Estimate daily station erosivity using a cold/warm-season rainfall model and select stations within the study boundary. | Daily station Excel files and a boundary shapefile → station Excel files with an `erosion` column. |
| [`aggregate_station_annual_erosivity.py`](aggregate_station_annual_erosivity.py) | Sum uncorrected daily station erosivity by station. | Daily station erosivity files for one year → an annual station Excel file. |
| [`correct_station_erosivity.py`](correct_station_erosivity.py) | Apply the annual correction to station daily estimates by proportional allocation. | Daily and annual station erosivity files joined by `StationId` → daily files with `corrected_erosion`. |

## Software

- **Python:** NumPy, rasterio, pandas, GeoPandas and Shapely; an Excel engine such as openpyxl is needed for `.xlsx` files.
- **ArcGIS:** `reconstruct_daily_rainfall.py` requires ArcPy and access to the Spatial Analyst tools. Run it in a compatible ArcGIS Python environment.
- **R:** the `terra` package and an R version supporting raw string literals.

The original production environment versions are not specified in these scripts; this repository does not provide a tested environment lockfile.

## Configuration and processing order

Edit the input/output paths, year and boundary path inside each script before execution. Create output directories where needed and use separate input/output locations. Some scripts overwrite existing outputs.

**Raster processing:** run `compute_daily_rainfall_fractions.py`, then `reconstruct_daily_rainfall.py`. Erosivity estimation from the resulting rainfall and calculation of the uncorrected annual raster are separate prerequisites for `correct_raster_erosivity.R`. Use `aggregate_half_monthly_erosivity.R` to aggregate the chosen daily erosivity rasters.

**Station processing:** run `calculate_station_daily_erosivity.py`, then `aggregate_station_annual_erosivity.py`, and finally `correct_station_erosivity.py`.

- Raster dates use `YYYYMMDD.tif`. The fraction script expects monthly filenames containing `YYYYMM` and ending in `Monthly.tif`, and writes `YYYYMMDD_Percentage.tif`. The reconstruction script expects downscaled monthly filenames beginning with `YYYYMM`. Provide one matching monthly file per month.
- Station inputs use `YYYYMMDD.xlsx`, with `StationId`, `Lon`, `Lat` and `PRE_Time_2020` (daily rainfall in mm). Confirm the coordinate reference system of station locations and the boundary before spatial selection.
- Use a complete, checked single-year input directory for each annual or half-monthly aggregation. Set the R `year` argument to that year: the current half-monthly script does not correctly filter a directory containing multiple years. Its outputs use `YYYYMM01.tif` and `YYYYMM02.tif` for the first and second half-month.
- Check raster alignment and NoData handling. Explicitly configure the ArcPy output coordinate system, cell size, snap raster and extent for the intended grid; the multiplication script does not itself fix these settings to 250 m.

## Model parameters and use

The station model uses a 10 mm daily rainfall threshold and an exponent of 1.7265, with a coefficient of 0.3937 for May–September and 0.3101 for October–April. Station erosivity values are rainfall-derived model estimates.

Both correction scripts implement `y_d = 0.8552*x_d + 478.62*x_d/X`, where `X` is the uncorrected annual total for the same pixel or station. For `X > 0`, summing the corrected daily values gives `0.8552*X + 478.62`. Check missing observations, duplicate station records and annual completeness before processing; zero annual totals require explicit handling before division. The scripts apply supplied coefficients rather than fit the regression.

Input data are not bundled. For dataset citation, use the citation and version information in the linked data-center record. Consult the accompanying manuscript for the scientific methods and evaluation design.
