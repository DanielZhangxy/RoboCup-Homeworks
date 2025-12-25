import random
import statistics

# 1. 生成10行3列的随机数文件（逗号分隔）
with open("data.csv", "w") as f:
    for _ in range(10):
        # 生成3个1~100的随机数，用逗号连接
        row = [str(random.randint(1, 100)) for _ in range(3)]
        f.write(",".join(row) + "\n")

# 2. 读取文件，提取第二列数据
second_col = []
with open("data.csv", "r") as f:
    for line in f:
        # 按逗号分割行，取索引1（第二列）并转成整数
        cols = line.strip().split(",")
        second_col.append(int(cols[1]))

# 3. 计算统计值
max_val = max(second_col)
min_val = min(second_col)
avg_val = sum(second_col) / len(second_col)
median_val = statistics.median(second_col)

# 4. 输出结果
print("第二列统计结果：")
print(f"- 最大值：{max_val}")
print(f"- 最小值：{min_val}")
print(f"- 平均值：{avg_val:.2f}")
print(f"- 中位数：{median_val}")