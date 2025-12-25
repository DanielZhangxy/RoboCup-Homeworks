from ultralytics import YOLO
# 加载训练好的 YOLO11 最佳模型
model = YOLO('runs/detect/mineral_water_yolo11_enhanced_nano2/weights/best.pt')

# 对验证集评估
metrics = model.val()
print(f"YOLO11 模型精度（mAP@0.5）：{metrics.box.map50:.4f}")
