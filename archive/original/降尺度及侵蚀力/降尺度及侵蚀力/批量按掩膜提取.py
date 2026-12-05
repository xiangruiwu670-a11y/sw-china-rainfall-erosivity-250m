# -*- coding: UTF-8 -*-
import os
import arcpy
from arcpy import env
from arcpy.sa import *

env.workspace = r"H:\硕士毕业方向\LSTM\LSTM降雨侵蚀力\谢云逐日降雨侵蚀力1（侵蚀性日降雨为大于10mm）\日降雨侵蚀力\1".decode('utf-8')  # 栅格数据位置
outpath = r'H:\硕士毕业方向\LSTM\LSTM降雨侵蚀力\谢云逐日降雨侵蚀力1（侵蚀性日降雨为大于10mm）\日降雨侵蚀力\2018'.decode('utf-8')  # 裁剪后存放位置
# 设置本地变量
rasters = arcpy.ListRasters('*', 'tif')
# inMaskData = ur'E:\重庆矢量边界\重庆\CQ\CQ.shp'  # 矢量边界存放位置
inMaskData = r'E:\全区范围边界\全区范围边界\全区.shp'  # 矢量边界存放位置

for raster in rasters:
    file_name = os.path.splitext(raster)[0]

    output_filename = os.path.join(outpath, file_name)

    if not arcpy.Exists(output_filename + '.tif'):
        arcpy.CheckOutExtension("Spatial")
        outExtractByMask = ExtractByMask(raster, inMaskData)

        # 保存时明确指定输出为 TIFF 格式
        outExtractByMask.save(output_filename + '.tif')
        print ("Processed %s" % file_name)
    else:
        print ("Skipped %s because it already exists" % file_name)

print('finished!')
