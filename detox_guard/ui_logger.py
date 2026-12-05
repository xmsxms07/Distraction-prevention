"""
웹캠 화면 상태 표시 및 종료 시 집중 기록 출력 모듈
"""

import cv2

# 상태별 표시 문구와 색상 (BGR)
STATUS_STYLE = {
    "focus": ("FOCUSING", (0, 200, 0)),
    "warning": ("WARNING!", (0, 0, 255)),
}

BAR_HEIGHT = 50
FONT = cv2.FONT_HERSHEY_SIMPLEX


def _normalize_status(status):
    """bool(True=경고) 또는 문자열을 'focus' / 'warning'으로 변환"""
    if isinstance(status, bool):
        return "warning" if status else "focus"
    if str(status).strip().lower() in ("warning", "warn", "경고", "distracted"):
        return "warning"
    return "focus"


def draw_status(frame, status, focus_time=None):
    """
    웹캠 화면 상단에 현재 상태와 집중 시간을 표시하고 frame을 반환

    status: 경고 여부(bool) 또는 상태 문자열
    focus_time: "MM:SS" 형태의 집중 시간 (생략 가능)
    """
    if frame is None or frame.size == 0:
        return frame

    key = _normalize_status(status)
    label, color = STATUS_STYLE[key]
    height, width = frame.shape[:2]

    # 상단 반투명 바
    overlay = frame.copy()
    cv2.rectangle(overlay, (0, 0), (width, BAR_HEIGHT), (0, 0, 0), -1)
    cv2.addWeighted(overlay, 0.6, frame, 0.4, 0, frame)

    # 상태 표시
    cv2.circle(frame, (25, BAR_HEIGHT // 2), 10, color, -1)
    cv2.putText(frame, label, (45, 34), FONT, 0.9, color, 2, cv2.LINE_AA)

    # 집중 시간 (오른쪽 정렬)
    if focus_time:
        text = f"Focus {focus_time}"
        (text_w, _), _ = cv2.getTextSize(text, FONT, 0.8, 2)
        cv2.putText(frame, text, (width - text_w - 15, 33), FONT, 0.8,
                    (255, 255, 255), 2, cv2.LINE_AA)

    # 경고 시 빨간 테두리
    if key == "warning":
        cv2.rectangle(frame, (0, 0), (width - 1, height - 1), color, 6)

    return frame


def print_summary(summary=None, focus_time=None, warning_count=None):
    """
    종료 시 총 집중 시간과 경고 횟수를 콘솔에 출력

    print_summary(timer.get_summary()) 또는
    print_summary(focus_time="05:23", warning_count=2) 형태로 사용
    """
    summary = summary or {}
    focus_time = focus_time or summary.get("focus_time", "00:00")
    if warning_count is None:
        warning_count = summary.get("warning_count", 0)

    line = "=" * 34
    print(line)
    print("      📊 디톡스 가드 집중 기록")
    print(line)
    print(f"  총 집중 시간 : {focus_time}")
    print(f"  경고 횟수    : {warning_count}회")
    print(line)
    if warning_count == 0:
        print("  완벽해요! 딴짓 없이 집중했습니다 ")
    else:
        print("  수고했어요! 다음엔 경고를 줄여봐요 ")
    print(line)
