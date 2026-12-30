import pandas as pd
# 读取Excel文件
df = pd.read_excel('data/lag/merged.xlsx')
# 将'Max t'为空的行填充为r(0)，或者您可以替换为其他适当的值
df['Max t'] = df['Max t'].fillna('r(0)')

grouped = df.groupby('Max t')
# # 创建一个空的DataFrame，用于存储处理后的数据
result_df = pd.DataFrame()
for key, group in grouped:
    number = int(key[2:-1])
    dfCopy=group.copy() #把数组进行复制，避免替换
    if number:
        for i in range(len(dfCopy.columns)-number-1):
            dfCopy.iloc[:, i] = group.iloc[:, i + number]  # 使用第i+number列的值替代第i列
    result_df = pd.concat([result_df, dfCopy], ignore_index=False)  # 将处理后的组数据添加到结果数据框
# 按原始数据框的索引排序结果数据框
result_df = result_df.sort_index()
result_df
result_df.to_excel('data/lag/shifted.xlsx', index=False)
#该代码为根据滞后期替换相应滞后期的NDVI,其中NAN值认为不滞后（最后3列为下一年的数据，替换不准确，可以删除）
