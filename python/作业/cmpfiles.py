# 1. 读取两个文件的内容（按行存储）
with open("test.txt", "r") as f1:
    lines1 = f1.readlines()
with open("copy_test.txt", "r") as f2:
    lines2 = f2.readlines()

# 2. 对比每行内容，记录不同行的编号
diff_lines = []
# 按行数较多的文件遍历，避免遗漏
max_lines = max(len(lines1), len(lines2))
for line_num in range(max_lines):
    # 获取当前行（行数不足时用空字符串代替）
    line1 = lines1[line_num].strip() if line_num < len(lines1) else ""
    line2 = lines2[line_num].strip() if line_num < len(lines2) else ""

    if line1 != line2:
        diff_lines.append(line_num + 1)  # 行号从1开始

# 3. 输出结果
if diff_lines:
    print(f"不同的行编号：{diff_lines}")
else:
    print("两个文件的所有行内容均相同")