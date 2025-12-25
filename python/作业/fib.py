# 初始化前两项
a, b = 0, 1
# 输出前20项
for _ in range(20):
    print(a, end=' ')
    a, b = b, a + b  # 递推更新