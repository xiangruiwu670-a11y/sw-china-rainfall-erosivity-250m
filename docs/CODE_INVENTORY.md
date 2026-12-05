# Code inventory

All files below are preserved originals. “Core” means relevant to the calculation chain, not verified publication-ready.

| Script | Role | Purpose |
|---|---|---|
| [侵蚀力修正.R](../archive/original/侵蚀力修正.R) | core | Redistribute annual linear correction to daily rasters |
| [哑铃图2.py](../archive/original/哑铃图2.py) | figure | Multiscale summary figure; inspect units and summary input |
| [殷水清模型.R](../archive/original/殷水清模型.R) | core | Raster daily erosivity: cold/warm season model |
| [研究区侵蚀力精度验证.py](../archive/original/研究区侵蚀力精度验证.py) | core | Uncorrected raster/station evaluation; archived run configuration |
| [研究区侵蚀力精度验证_修正后.py](../archive/original/研究区侵蚀力精度验证_修正后.py) | core | Corrected raster/station evaluation; archived run configuration |
| [逐日侵蚀累积为半月.R](../archive/original/逐日侵蚀累积为半月.R) | core | Aggregate daily rasters to half-month totals; year-filter issue |
| [降尺度及侵蚀力/降尺度及侵蚀力/侵蚀力散点图.py](../archive/original/降尺度及侵蚀力/降尺度及侵蚀力/侵蚀力散点图.py) | figure | Scatter plot; regression-line implementation needs repair |
| [降尺度及侵蚀力/降尺度及侵蚀力/侵蚀力散点图_原.py](../archive/original/降尺度及侵蚀力/降尺度及侵蚀力/侵蚀力散点图_原.py) | figure | Scatter plot variant; regression-line implementation needs repair |
| [降尺度及侵蚀力/降尺度及侵蚀力/修改降水名称去掉多余tif.py](../archive/original/降尺度及侵蚀力/降尺度及侵蚀力/修改降水名称去掉多余tif.py) | utility | Copy and rename raster files |
| [降尺度及侵蚀力/降尺度及侵蚀力/创建文件夹.py](../archive/original/降尺度及侵蚀力/降尺度及侵蚀力/创建文件夹.py) | utility | Create working directories |
| [降尺度及侵蚀力/降尺度及侵蚀力/批量按掩膜提取.py](../archive/original/降尺度及侵蚀力/降尺度及侵蚀力/批量按掩膜提取.py) | utility | Mask extraction; legacy Python string handling |
| [降尺度及侵蚀力/降尺度及侵蚀力/日数据弥补边缘值.py](../archive/original/降尺度及侵蚀力/降尺度及侵蚀力/日数据弥补边缘值.py) | conditional | Fill null cells from 15 by 15 cell neighbourhood; confirm production use |
| [降尺度及侵蚀力/降尺度及侵蚀力/栅格求和1.py](../archive/original/降尺度及侵蚀力/降尺度及侵蚀力/栅格求和1.py) | alternative | ArcPy raster summation; time selection must be configured |
| [降尺度及侵蚀力/降尺度及侵蚀力/栅格求和2.py](../archive/original/降尺度及侵蚀力/降尺度及侵蚀力/栅格求和2.py) | alternative | GDAL raster summation; isolate output from input directory |
| [降尺度及侵蚀力/降尺度及侵蚀力/研究区侵蚀力精度验证.py](../archive/original/降尺度及侵蚀力/降尺度及侵蚀力/研究区侵蚀力精度验证.py) | core | Uncorrected raster/station evaluation; archived run configuration |
| [降尺度及侵蚀力/降尺度及侵蚀力/研究区侵蚀力精度验证_修正后.py](../archive/original/降尺度及侵蚀力/降尺度及侵蚀力/研究区侵蚀力精度验证_修正后.py) | core | Corrected raster/station evaluation; archived run configuration |
| [降尺度及侵蚀力/降尺度及侵蚀力/站点侵蚀力修正.py](../archive/original/降尺度及侵蚀力/降尺度及侵蚀力/站点侵蚀力修正.py) | core | Station daily redistribution of annual correction |
| [降尺度及侵蚀力/降尺度及侵蚀力/站点月excel分解到日.py](../archive/original/降尺度及侵蚀力/降尺度及侵蚀力/站点月excel分解到日.py) | utility | Split existing daily station records into daily files |
| [降尺度及侵蚀力/降尺度及侵蚀力/站点逐日R累加到年_correct.py](../archive/original/降尺度及侵蚀力/降尺度及侵蚀力/站点逐日R累加到年_correct.py) | core | Aggregate corrected station daily estimates to annual totals |
| [降尺度及侵蚀力/降尺度及侵蚀力/站点逐日R累加到年_erosion.py](../archive/original/降尺度及侵蚀力/降尺度及侵蚀力/站点逐日R累加到年_erosion.py) | core | Aggregate uncorrected station daily estimates to annual totals |
| [降尺度及侵蚀力/降尺度及侵蚀力/计算逐日降占比.py](../archive/original/降尺度及侵蚀力/降尺度及侵蚀力/计算逐日降占比.py) | core | IMERG daily-to-monthly rainfall proportions |
| [降尺度及侵蚀力/降尺度及侵蚀力/谢云计算站点降雨侵蚀力1.py](../archive/original/降尺度及侵蚀力/降尺度及侵蚀力/谢云计算站点降雨侵蚀力1.py) | core | Station daily erosivity estimates |
| [降尺度及侵蚀力/降尺度及侵蚀力/谢云逐日计算降雨侵蚀1.py](../archive/original/降尺度及侵蚀力/降尺度及侵蚀力/谢云逐日计算降雨侵蚀1.py) | alternative | Alternative Python daily raster erosivity implementation |
| [降尺度及侵蚀力/降尺度及侵蚀力/重采样-双线性内插.py](../archive/original/降尺度及侵蚀力/降尺度及侵蚀力/重采样-双线性内插.py) | utility | Reprojection/resampling to a reference resolution |
| [降尺度及侵蚀力/降尺度及侵蚀力/降尺度日数据.py](../archive/original/降尺度及侵蚀力/降尺度及侵蚀力/降尺度日数据.py) | core | Temporal disaggregation by multiplying daily proportions and monthly fields |

## Selection notes

- Root and ZIP-extracted evaluation scripts have different station/year/path settings. Retain both until the actual production run is identified; do not silently select one as authoritative.
- `降尺度日数据.py` performs temporal multiplication and is not the missing spatial MGWR fitting routine.
- `站点月excel分解到日.py` separates existing dated records; it does not infer daily rainfall from monthly totals.
- Plotting and file-management scripts are supplementary. Keep their known issues visible until repaired and checked.
- No input datasets or derived accuracy spreadsheets are bundled. The archive has no complete frozen station–raster paired table sufficient to reproduce all manuscript metrics.
