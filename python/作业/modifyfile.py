# 1. 读取test.txt的原始内容
with open("test.txt", "r") as f:
    content = f.read()

# 2. 在开头和结尾追加字符串"python"
modified_content = "python" + content + "python"

# 3. 将修改后的内容写回文件
with open("test.txt", "w") as f:
    f.write(modified_content)

print("文件已修改：")
print("- 开头追加：python")
print("- 结尾追加：python")