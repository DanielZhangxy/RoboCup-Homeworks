import os
import random
import string

# 1. 获取用户输入
file_count = int(input("请输入要创建的文件数量："))
line_per_file = int(input("请输入每个文件的行数："))

# 2. 创建test目录
test_dir = "test"
os.makedirs(test_dir, exist_ok=True)

# 3. 批量创建文件并写入随机字符
for i in range(file_count):
    # 生成初始文件名（如file_1.txt）
    filename = f"file_{i + 1}.txt"
    file_path = os.path.join(test_dir, filename)

    # 写入随机字符内容
    with open(file_path, "w") as f:
        for _ in range(line_per_file):
            # 生成10~20个可打印字符的行
            line = ''.join(random.choices(string.printable.strip(), k=random.randint(10, 20)))
            f.write(line + "\n")

# 4. 遍历目录，修改文件名和文件内容
for old_name in os.listdir(test_dir):
    old_path = os.path.join(test_dir, old_name)
    if os.path.isfile(old_path):
        # 步骤1：修改文件名（末尾加python）
        new_name = f"{os.path.splitext(old_name)[0]}_python{os.path.splitext(old_name)[1]}"
        new_path = os.path.join(test_dir, new_name)
        os.rename(old_path, new_path)

        # 步骤2：修改文件内容（每行末尾加python）
        with open(new_path, "r+") as f:
            lines = f.readlines()
            # 每行末尾追加python
            modified_lines = [line.strip() + "python\n" for line in lines]
            f.seek(0)
            f.writelines(modified_lines)
            f.truncate()

print("操作完成：")
print(f"- 已在test目录创建{file_count}个文件")
print("- 所有文件名已追加'python'")
print("- 所有文件的每行内容已追加'python'")