# Environment and dependencies

The actual production software versions were not supplied. The following packages are inferred from imports, not a tested lockfile. Python AST parsing only is performed during packaging.

- Python packages include NumPy, pandas, SciPy, scikit-learn, rasterio, GDAL (`osgeo`), GeoPandas, Shapely and Matplotlib. Excel I/O may require openpyxl or a version-appropriate reader for the input format.
- Several scripts require `arcpy` and ArcGIS tools including the Spatial Analyst extension. ArcPy is supplied with an appropriate ArcGIS installation, not an ordinary standalone pip dependency.
- R raster scripts require `terra`. Raw string literals in the archived R files require a compatible R version (R 4.0 or later).
- Use the ArcGIS-supported Python environment for ArcPy scripts. Record the exact ArcGIS version and extension availability. Do not assume all archived scripts use one compatible environment.
- Paths, dates, station lists, field names, raster filenames and output locations are currently embedded in individual archived scripts. The production configuration template is documentation only; it is not yet wired into these scripts.

Before reproducing published results, record a tested environment export for each runtime. Do not install the inferred dependencies blindly into an existing research environment.
