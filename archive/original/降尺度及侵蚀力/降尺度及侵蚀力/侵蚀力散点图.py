import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # 使用非交互式后端
import matplotlib.pyplot as plt
from scipy import stats
from matplotlib import rcParams
from statistics import mean
from sklearn.metrics import explained_variance_score,r2_score,median_absolute_error,mean_squared_error,mean_absolute_error
from scipy.stats import pearsonr

df = pd.read_csv(r"C:\Users\later\Desktop\2017-2023_day.csv", encoding='gbk')

print(df.head())  # 查看前几行数据，确认读取成功
# y = df['corrected_erosion'].astype(float); x = df['Matched_Values'].astype(float)
# y = df['erosion'].astype(float); x = df['Matched_Values'].astype(float)
y = df['PRE_Time_2020'].astype(float); x = df['Matched_Values'].astype(float)

# 计算散点密度
yx = np.vstack([y, x])
z = stats.gaussian_kde(yx)(yx)
idx = z.argsort()
y, x, z = y.iloc[idx], x.iloc[idx], z[idx]

# 拟合（若换MK，自行操作）最小二乘
def slope(ys, xs):
    m = (((mean(ys) * mean(xs)) - mean(ys * xs)) / ((mean(ys) * mean(xs)) - mean(ys * xs)))
    b = mean(xs) - m * mean(ys)
    return m, b
k, b = slope(y, x)
regression_line = []
for a in y:
    regression_line.append((k * a) + b)

BIAS = (sum(x) / sum(y)) - 1
MSE = mean_squared_error(y, x)
RMSE = np.power(MSE, 0.5)
R = pearsonr(y, x)[0]
MAE = mean_absolute_error(y, x)
EV = explained_variance_score(y, x)
NSE = 1 - (RMSE ** 2 / np.var(y))

config = {"font.family":'Times New Roman',"font.size": 10,"font.weight": 4,"mathtext.fontset":'stix'}

fig, ax = plt.subplots(figsize=(6, 4), dpi=500)
scatter = ax.scatter(x, y, marker='o', c=z * 100, edgecolors=None, s=20, cmap='RdBu_r',  alpha=0.8)
cbar = plt.colorbar(scatter, shrink=1, orientation='vertical', extend='both', pad=0.015, aspect=30, label='Scatter Density')
cbar.ax.yaxis.label.set_fontname('Times New Roman')
plt.plot([0, 200], [0, 200], 'red', lw=1.5, linestyle='--', label='1:1 line')#日
# plt.plot([0, 600], [0, 600], 'red', lw=1.5, linestyle='--', label='1:1 line')#月
# plt.plot([0, 12000], [0, 12000], 'red', lw=1.5, linestyle='--', label='1:1 line')#年
plt.plot(y, regression_line, 'black', lw=1.5, label='Regression Line')
ax.grid(True, linestyle='--', alpha=0.2)

ax.tick_params(axis='y', labelsize=8)  # 调整 x 轴上数字的字体大小为 8
ax.tick_params(axis='x', labelsize=8)  # 调整 y 轴上数字的字体大小为 8
plt.xlabel('GPM (mm/day)', fontname='Times New Roman', fontsize=10, fontweight=4)  # 设置横坐标标签字体和大小
plt.ylabel('Observations (mm/day)', fontname='Times New Roman', fontsize=10, fontweight=4)  # 设置纵坐标标签字体和大小
# plt.xlabel('GPM (mm/month)', fontname='Times New Roman', fontsize=10, fontweight=4)  # 设置横坐标标签字体和大小
# plt.ylabel('Observations (mm/month)', fontname='Times New Roman', fontsize=10, fontweight=4)  # 设置纵坐标标签字体和大小
# plt.ylabel('Station Erosivity (MJ·mm/ (hm2·h·a)', fontname='Times New Roman', fontsize=10, fontweight=4)  # 设置横坐标标签字体和大小
# plt.xlabel('GPM Erosivity (MJ·mm/ (hm2·h·a)', fontname='Times New Roman', fontsize=10, fontweight=4)  # 设置纵坐标标签字体和大小

plt.text(135,70, '$R=%.3f$' % R, family='Times New Roman', fontsize=8, horizontalalignment='left')
plt.text(135,45, '$MAE=%.3f$' % MAE, family = 'Times New Roman', fontsize=8, horizontalalignment='left')
plt.text(135,30, '$RMSE=%.3f$' % RMSE, family = 'Times New Roman', fontsize=8, horizontalalignment='left')
plt.text(135,10, '$BIAS=%.3f$' % BIAS, family = 'Times New Roman', fontsize=8, horizontalalignment='left')#日
# plt.text(410,200, '$R=%.3f$' % R, family='Times New Roman', fontsize=8, horizontalalignment='left')
# plt.text(410,150, '$MAE=%.3f$' % MAE, family = 'Times New Roman', fontsize=8, horizontalalignment='left')
# plt.text(410,100, '$RMSE=%.3f$' % RMSE, family = 'Times New Roman', fontsize=8, horizontalalignment='left')
# plt.text(410,50, '$BIAS=%.3f$' % BIAS, family = 'Times New Roman', fontsize=8, horizontalalignment='left')#月
# plt.text(8000,5500, '$R=%.3f$' % R, family='Times New Roman', fontsize=8, horizontalalignment='left')
# plt.text(8000,4000, '$MAE=%.3f$' % MAE, family = 'Times New Roman', fontsize=8, horizontalalignment='left')
# plt.text(8000,2500, '$RMSE=%.3f$' % RMSE, family = 'Times New Roman', fontsize=8, horizontalalignment='left')
# plt.text(8000,1000, '$BIAS=%.3f$' % BIAS, family = 'Times New Roman', fontsize=8, horizontalalignment='left')#年

plt.axis([0, 200, 0, 200])  # 设置线的范围，日
# plt.axis([0, 600, 0, 600])  # 设置线的范围，月
# plt.axis([0, 12000, 0, 12000])  # 设置线的范围，年
#ax.legend(loc='upper left', frameon = False)
plt.legend(prop={'family': 'Times New Roman', 'size': 10}, loc='upper left', frameon=False, bbox_to_anchor=(0, 0.95))
plt.savefig(r"C:\Users\later\Desktop\test2.png", dpi=500)  # 设置输出图片分辨率为 500 dpi
plt.show()
#该代码用于绘制散点图，但是输入数据是CSV文件，也就是要把两列数据存放在CSV数据表中