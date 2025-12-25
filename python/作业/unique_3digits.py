count = 0  # 用于统计符合条件的三位数数量
result = []  # 存储所有符合条件的三位数

# 遍历百位可能的数字（1-4）
for hundreds in range(1, 5):
    # 遍历十位可能的数字（1-4）
    for tens in range(1, 5):
        # 遍历个位可能的数字（1-4）
        for units in range(1, 5):
            # 确保三个位的数字互不重复
            if hundreds != tens and tens != units and hundreds != units:
                num = hundreds * 100 + tens * 10 + units  # 组成三位数
                result.append(num)
                count += 1

# 输出结果
print(f"能组成 {count} 个互不相同且无重复数字的三位数")
print("分别是：", result)