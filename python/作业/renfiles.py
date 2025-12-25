from pathlib import Path
import random

img_dir = Path("img")
png_files = list(img_dir.glob("*.png"))
selected = random.sample(png_files, 50)

print("=== 重命名情况 ===")
for file in selected:
    new_path = file.with_suffix(".jpg")
    file.rename(new_path)
    print(f"已将: {file.name} → 改为: {new_path.name}")
print("=== 完成！共修改50个文件 ===")