from ultralytics import YOLO

# 加载 YOLO11 nano 模型（轻量版，适合入门）
# 也可以用 yolo11s.pt (small) / yolo11m.pt (medium) / yolo11l.pt (large)
model = YOLO('yolo11n.pt')
print("预训练模型已加载")
# 启动训练（参数和 YOLOv8 一致）
results = model.train(
    data='./datasets/enhanced_dataset/dataset.yaml',  # 你的数据集配置文件路径
    epochs=800,                          # 训练轮数
    imgsz=960,                          # 输入图像尺寸
    batch=16,                           # 批次大小（根据 GPU 显存调整）
    device=0,                           # 使用 ROCm GPU（0 表示第一块 GPU）
    patience=50,                        # 早停策略：15 轮无提升则停止
    save=True,                          # 保存最佳模型
    name='mineral_water_yolo11_enhanced_minimum',        # 实验名称
    augment=False
)


