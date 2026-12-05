import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.axes_grid1.inset_locator import mark_inset

# ==========================================
# 全局字体设置：全部改为 Times New Roman
# ==========================================
plt.rcParams['font.family'] = 'Times New Roman'

plt.rcParams['mathtext.fontset'] = 'custom'
plt.rcParams['mathtext.rm'] = 'Times New Roman'
plt.rcParams['mathtext.it'] = 'Times New Roman:italic'
plt.rcParams['mathtext.bf'] = 'Times New Roman:bold'

plt.rcParams['axes.unicode_minus'] = False


# 1. 设置文件路径 (保持您的实际路径)
file_path = r'D:\1_MXX_data\侵蚀力验证结果汇总\侵蚀力验证结果汇总\250_精度验证汇总.xlsx'

try:
    df = pd.read_excel(file_path)

    # 2. 数据清洗与预处理
    time_order = ['日', '半月', '月']

    df['时间尺度'] = pd.Categorical(
        df['时间尺度'],
        categories=time_order,
        ordered=True
    )

    plot_data = df.groupby('时间尺度').mean(numeric_only=True)

    metrics = ['R', 'RMSE', 'MAE', 'BIAS']

    titles = [
        '(a) R Performance Comparison',
        '(b) RMSE Performance Comparison',
        '(c) MAE Performance Comparison',
        '(d) BIAS Performance Comparison'
    ]

    label_map = {
        '日': 'Day',
        '半月': 'Half-Month',
        '月': 'Month'
    }

    # 3. 放大镜配置参数
    inset_configs = {

        'R': {
            1: [0.08, 0.32, 0.28, 0.22],
            2: [0.08, 0.60, 0.28, 0.22]
        },

        'RMSE': {
            0: [0.65, 0.05, 0.28, 0.22],
            1: [0.08, 0.32, 0.28, 0.22],
            2: [0.08, 0.60, 0.28, 0.22]
        },

        'MAE': {
            0: [0.65, 0.05, 0.28, 0.22]
        }
    }

    # 4. 开始绘图
    fig, axes = plt.subplots(2, 2, figsize=(18, 15))

    fig.subplots_adjust(
        hspace=0.35,
        wspace=0.25
    )

    colors = {
        'Before': '#E65100',
        'After': '#1976D2'
    }

    for i, metric in enumerate(metrics):

        ax = axes[i // 2, i % 2]

        before_col = f'校正前_{metric}'
        after_col = f'校正后_{metric}'

        y_pos = np.arange(len(time_order))

        before_vals = plot_data[before_col].values
        after_vals = plot_data[after_col].values

        ax.set_ylim(-0.5, len(time_order) - 0.5)

        # ==========================================
        # 主图绘制
        # ==========================================
        for y, b, a in zip(y_pos, before_vals, after_vals):

            ax.plot(
                [b, a],
                [y, y],

                color='darkgrey',

                zorder=1,

                linewidth=1.5
            )

            ax.scatter(
                b,
                y,

                color=colors['Before'],

                s=100,

                label='Before Correction' if y == 0 else "",

                zorder=2
            )

            ax.scatter(
                a,
                y,

                color=colors['After'],

                s=100,

                label='After Correction' if y == 0 else "",

                zorder=2
            )

            has_inset = (
                metric in inset_configs
                and y in inset_configs[metric]
            )

            if not has_inset:

                offset = 0.12

                ax.text(
                    b,
                    y + offset,

                    f'{b:.3f}',

                    color=colors['Before'],

                    ha='center',
                    va='bottom',

                    fontsize=14,

                    fontweight='bold',

                    fontname='Times New Roman'
                )

                ax.text(
                    a,
                    y - offset,

                    f'{a:.3f}',

                    color=colors['After'],

                    ha='center',
                    va='top',

                    fontsize=14,

                    fontweight='bold',

                    fontname='Times New Roman'
                )

        # ==========================================
        # 放大镜子图
        # ==========================================
        if metric in inset_configs:

            for idx, bounds in inset_configs[metric].items():

                b_val = before_vals[idx]
                a_val = after_vals[idx]

                axins = ax.inset_axes(bounds)

                axins.plot(
                    [b_val, a_val],
                    [idx, idx],

                    color='darkgrey',

                    zorder=1,

                    linewidth=1.5
                )

                axins.scatter(
                    b_val,
                    idx,

                    color=colors['Before'],

                    s=80,

                    zorder=2
                )

                axins.scatter(
                    a_val,
                    idx,

                    color=colors['After'],

                    s=80,

                    zorder=2
                )

                axins.set_ylim(
                    idx - 0.22,
                    idx + 0.22
                )

                axins.text(
                    b_val,
                    idx + 0.08,

                    f'{b_val:.3f}',

                    color=colors['Before'],

                    ha='center',
                    va='bottom',

                    fontsize=14,

                    fontweight='bold',

                    fontname='Times New Roman'
                )

                axins.text(
                    a_val,
                    idx - 0.08,

                    f'{a_val:.3f}',

                    color=colors['After'],

                    ha='center',
                    va='top',

                    fontsize=14,

                    fontweight='bold',

                    fontname='Times New Roman'
                )

                x_padding = (
                    abs(a_val - b_val) * 1.5
                    if abs(a_val - b_val) > 0
                    else 0.5
                )

                x_padding = max(x_padding, 0.01)

                axins.set_xlim(
                    min(b_val, a_val) - x_padding,
                    max(b_val, a_val) + x_padding
                )

                axins.set_yticks([])

                axins.tick_params(
                    axis='x',

                    labelsize=12,

                    pad=2
                )

                # 放大镜刻度字体
                for label in axins.get_xticklabels():

                    label.set_fontname('Times New Roman')

                    label.set_fontweight('bold')

                for spine in axins.spines.values():

                    spine.set_color('gray')

                    spine.set_linestyle('--')

                    spine.set_alpha(0.8)

                axins.patch.set_alpha(0.95)

                mark_inset(
                    ax,
                    axins,

                    loc1=2,
                    loc2=3,

                    fc="none",

                    ec="gray",

                    lw=1.0,

                    linestyle=':',

                    zorder=3,

                    alpha=0.6
                )

        # ==========================================
        # Y轴标签
        # ==========================================
        ax.set_yticks(y_pos)

        ax.set_yticklabels(
            [label_map[t] for t in time_order],

            fontweight='bold',

            fontsize=15,

            fontname='Times New Roman'
        )

        # ==========================================
        # 标题
        # ==========================================
        ax.set_title(
            titles[i],

            loc='center',

            pad=20,

            fontsize=18,

            fontweight='bold',

            fontname='Times New Roman'
        )

        # ==========================================
        # RMSE / MAE 单位
        # ==========================================
        if metric in ['RMSE', 'MAE']:

            ax.annotate(
                '(mm)',

                xy=(1.0, 0),

                xycoords='axes fraction',

                xytext=(10, -12),

                textcoords='offset points',

                fontsize=15,

                fontweight='bold',

                fontname='Times New Roman',

                ha='left',

                va='center'
            )

        # ==========================================
        # 网格与边框
        # ==========================================
        ax.grid(
            axis='x',

            linestyle='--',

            alpha=0.5
        )

        ax.spines['top'].set_visible(False)

        ax.spines['right'].set_visible(False)

        # ==========================================
        # 坐标轴刻度字体
        # ==========================================
        for label in ax.get_xticklabels():

            label.set_fontname('Times New Roman')

            label.set_fontweight('bold')

            label.set_fontsize(14)

        # ==========================================
        # 图例
        # ==========================================
        if i == 0:

            ax.legend(
                loc='upper left',

                bbox_to_anchor=(0.02, 1.05),

                frameon=False,

                fontsize=14,

                prop={
                    'family': 'Times New Roman',
                    'weight': 'bold',
                    'size': 14
                }
            )

    plt.tight_layout()

    plt.savefig(
        r"D:\1_MXX_data\图\250m\图 8 2015-2024年模型校正前后月、半月、日降水侵蚀力精度.png",

        dpi=600,

        bbox_inches='tight'
    )

    plt.show()

except Exception as e:

    print(f"运行出错: {e}")