import random

# 打开文件并写入100000行随机数
with open("data.txt", "w") as f:
    for _ in range(100000):
        num = random.randint(1, 100)
        f.write(f"{num}\n")