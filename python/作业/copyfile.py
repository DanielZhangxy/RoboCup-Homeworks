import random
import string

# 1. 获取用户指定的行数
line_count = int(input("请输入文件的行数: "))

# 2. 生成test.txt：每行包含ASCII非控制字符（字母、数字、符号）
# ASCII非控制字符范围：32（空格）~126（~），也可直接用string.printable（包含所有可打印字符）
with open("test.txt", "w") as f:
    for _ in range(line_count):
        # 每行生成随机长度（10~20字符）的可打印字符串
        line = ''.join(random.choices(string.printable.strip(), k=random.randint(10, 20)))
        f.write(line + "\n")

# 3. 复制文件到copy_test.txt
with open("test.txt", "r") as src, open("copy_test.txt", "w") as dst:
    dst.write(src.read())

print("文件已生成并复制完成：")
print("- 原文件：test.txt")
print("- 复制文件：copy_test.txt")