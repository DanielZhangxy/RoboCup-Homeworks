import os
import shutil
from sklearn.model_selection import train_test_split

# 配置你的数据集路径
dataset_root = "./datasets/enhanced_dataset"  # 替换为你的数据集根目录
train_ratio = 0.8  # 训练集比例
random_seed = 42   # 确保拆分结果一致

# 原始图片和标签路径
raw_images_dir = os.path.join(dataset_root, "images")
raw_labels_dir = os.path.join(dataset_root, "labels")

# 创建拆分后的目录结构
train_images_dir = os.path.join(dataset_root, "images", "train")
val_images_dir = os.path.join(dataset_root, "images", "val")
train_labels_dir = os.path.join(dataset_root, "labels", "train")
val_labels_dir = os.path.join(dataset_root, "labels", "val")

for dir_path in [train_images_dir, val_images_dir, train_labels_dir, val_labels_dir]:
    os.makedirs(dir_path, exist_ok=True)

# 获取所有图片文件（过滤支持的格式）
image_extensions = (".jpg", ".jpeg", ".png", ".bmp", ".webp")
image_files = [f for f in os.listdir(raw_images_dir) if f.lower().endswith(image_extensions)]

# 拆分训练集和验证集
train_files, val_files = train_test_split(image_files, train_size=train_ratio, random_state=random_seed)

# 复制训练集文件
for f in train_files:
    # 复制图片
    shutil.copy(os.path.join(raw_images_dir, f), os.path.join(train_images_dir, f))
    # 复制对应的标签文件
    label_file = os.path.splitext(f)[0] + ".txt"
    if os.path.exists(os.path.join(raw_labels_dir, label_file)):
        shutil.copy(os.path.join(raw_labels_dir, label_file), os.path.join(train_labels_dir, label_file))
    else:
        print("missing file:", os.path.join(raw_labels_dir, label_file))

# 复制验证集文件
for f in val_files:
    shutil.copy(os.path.join(raw_images_dir, f), os.path.join(val_images_dir, f))
    label_file = os.path.splitext(f)[0] + ".txt"
    if os.path.exists(os.path.join(raw_labels_dir, label_file)):
        shutil.copy(os.path.join(raw_labels_dir, label_file), os.path.join(val_labels_dir, label_file))
    else:
        print("missing file:", os.path.join(raw_labels_dir, label_file))

print(f"拆分完成！训练集{len(train_files)}张，验证集{len(val_files)}张")
