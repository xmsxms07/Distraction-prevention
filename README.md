# Distraction Prevention (디톡스 가드)

## 1. 프로젝트 소개

Distraction Prevention은 웹캠을 활용하여 사용자의 집중 상태를 확인하고, 집중을 방해하는 행동이 감지되면 경고를 제공하는 프로그램입니다.

얼굴 감지와 스마트폰 감지 기능을 통해 사용자의 집중 여부를 판단하고, 집중 시간과 경고 횟수를 기록합니다.

## 2. 주요 기능

- **얼굴 감지**: 웹캠 화면에서 얼굴이 감지되지 않으면 경고
- **스마트폰 감지**: YOLO 모델을 활용하여 스마트폰 감지
- **집중 상태 표시**: 화면에 집중 및 경고 상태 표시
- **경고 알림**: 집중이 흐트러지면 경고음과 메시지 출력
- **집중 기록**: 총 집중 시간과 경고 횟수 기록

## 3. 개발 환경 및 사용 기술

- Language: Python
- Computer Vision: OpenCV
- Object Detection: YOLO11n
- Library: Ultralytics

## 4. 프로젝트 구조

```text
Distraction-prevention/
├── main.py
├── requirements.txt
└── detox_guard/
    ├── __init__.py
    ├── face_detector.py
    ├── phone_detector.py
    ├── ui_logger.py
    └── alert_timer.py
```

## 5. 설치 및 실행 방법

### ① 저장소 복제

```bash
git clone https://github.com/xmsxms07/Distraction-prevention.git
cd Distraction-prevention
```

### ② 라이브러리 설치

```bash
python -m pip install -r requirements.txt
```

### ③ 프로그램 실행

```bash
python main.py
```

### ④ 프로그램 종료

웹캠 화면에서 `q` 키를 누르면 프로그램이 종료되고 집중 기록이 출력됩니다.

## 6. 팀원별 역할

| 역할 | 담당 업무 |
|---|---|
| 오경진 | 프로젝트 총괄 및 메인 코드 통합, README 작성 |
| 양한서 | 얼굴 감지 기능 개발 |
| 고민수 | 스마트폰 감지 기능 개발 |
| 박서연 | UI 및 집중 기록 표시 |
| 김동해 | 타이머 및 경고 기능 |

## 7. 프로젝트 기대 효과

- 웹캠을 통한 집중 상태 확인
- 스마트폰 사용으로 인한 집중력 저하 방지
- 집중 시간과 경고 횟수를 통한 자기 관리 지원
