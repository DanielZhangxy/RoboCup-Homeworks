from ultralytics import YOLO

# 1. 加载训练好的模型
# 替换为你的最佳模型路径
model_path = './runs/detect/mineral_water_yolo11_enhanced_minimum/weights/best.pt'
model = YOLO(model_path)

# 2. 配置视频源和输出
input_video_path = './testImg/testvideo.mp4'  # 输入视频路径（可以是本地文件或摄像头0）

# 3. 视频预测参数配置
conf_threshold = 0.6  # 置信度阈值，过滤低置信度检测结果
iou_threshold = 0.45  # 交并比阈值，用于NMS（非极大值抑制）

# 4. 执行视频预测并保存结果
results = model.predict(
    source=input_video_path,  # 视频源
    conf=conf_threshold,      # 置信度阈值
    iou=iou_threshold,        # IOU阈值
    save=True,                # 自动保存结果视频
    save_dir='runs/detect/video_predict',  # 保存目录
    show=False,               # 不实时显示（如需显示设为True）
    stream=False,             # 非流式处理（适合短视频）
    device=0                  # 使用GPU加速（CPU设为'cpu'）
)