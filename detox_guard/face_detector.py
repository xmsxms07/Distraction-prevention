import cv2

_FACE_CASCADE = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)


def detect_face(frame) -> bool:
    if frame is None or frame.size == 0:
        return False

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = _FACE_CASCADE.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(60, 60),
    )
    return len(faces) > 0


if __name__ == "__main__":
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("웹캠을 열 수 없습니다.")
        exit()

    print("얼굴 감지 단독 테스트 시작 (종료하려면 'q' 키를 누르세요)")
    while True:
        ret, test_frame = cap.read()
        if not ret:
            break

        detected = detect_face(test_frame)
        status_text = "Face Detected: True" if detected else "Face Detected: False"
        color = (0, 255, 0) if detected else (0, 0, 255)

        cv2.putText(
            test_frame, status_text, (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2
        )
        cv2.imshow("Face Detector Test", test_frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()