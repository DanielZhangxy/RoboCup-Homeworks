from ultralytics import YOLO

# 1. 加载训练好的模型
# 替换为你训练好的模型路径（通常在 runs/detect/exp/weights/best.pt）
model = YOLO('./runs/detect/mineral_water_yolo112/weights/best.pt')

# 2. 对单张图片进行推理
# 替换为你的测试图片路径
image_path = './testImg/test3.jpeg'  # 可以是本地路径或网络URL

# 推理并启用可视化保存
results = model.predict(
    source=image_path,
    conf=0.75,  # 置信度阈值
    save=True,  # 自动保存标注后的图片到 runs/detect/predict 目录
    show_labels=True,  # 显示类别标签
    show_conf=True,  # 显示置信度
    line_width=2  # 检测框线条宽度
)
