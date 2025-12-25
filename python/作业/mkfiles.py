from pathlib import Path
import string
import random

# 创建img目录
img_dir = Path("img")
img_dir.mkdir(exist_ok=True)  # 目录不存在则创建

# 生成100个不同的文件名（示例：随机4位字符+png）
for _ in range(100):
    # 随机生成4位字符（字母+数字）作为文件名前缀
    fname = ''.join(random.choices(string.ascii_uppercase + string.digits, k=4)) + ".png"
    # 创建空文件
    (img_dir / fname).touch()