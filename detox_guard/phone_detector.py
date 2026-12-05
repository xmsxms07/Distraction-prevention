"""팀 프로젝트의 웹캠 프레임에서 스마트폰을 감지한다."""

from typing import Optional

import numpy as np
from ultralytics import YOLO


PHONE_CLASS_ID = 67  # COCO의 cell phone 클래스
MIN_CONFIDENCE = 0.60

# 모델을 한 번 불러오고 모든 프레임에서 재사용한다.
model = YOLO("yolo11n.pt")


def detect_phone(frame: Optional[np.ndarray]) -> bool:
    """프레임에서 스마트폰이 하나 이상 감지되면 True를 반환한다."""
    if frame is None or frame.size == 0:
        return False

    results = model.predict(
        source=frame,
        imgsz=960,
        classes=[PHONE_CLASS_ID],
        conf=MIN_CONFIDENCE,
        verbose=False,
    )

    if not results:
        return False

    boxes = results[0].boxes
    return boxes is not None and len(boxes) > 0
