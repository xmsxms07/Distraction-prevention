
import cv2

from detox_guard.face_detector import detect_face
from detox_guard.phone_detector import detect_phone
from detox_guard.ui_logger import draw_status, print_summary
from detox_guard.alert_timer import AlertTimer


def main():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("웹캠을 실행할 수 없습니다.")
        return

    timer = AlertTimer()
    frame_count = 0
    phone_detected = False

    while True:
        ret, frame = cap.read()

        if not ret:
            break

        face_detected = detect_face(frame)

        if frame_count % 3 == 0:
            phone_detected = detect_phone(frame)

        frame_count += 1

        is_distracted = not face_detected or phone_detected
        is_warning = timer.update(is_distracted)

        focus_time = timer.get_formatted_focus_time()
        frame = draw_status(frame, is_warning, focus_time)

        cv2.imshow("Distraction Prevention", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

    print_summary(timer.get_summary())


if __name__ == "__main__":
    main()
