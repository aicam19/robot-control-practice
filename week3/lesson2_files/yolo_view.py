# ==============================================================
# 파일: week3/lesson2_files/yolo_view.py
# 목적: 웹캠 영상에서 AI(YOLO)로 정한 물체를 찾아 화면에 보여 줍니다.
# 쓰는 곳: 노트북(웹캠 연결)
# 준비: python -m pip install ultralytics
# 실행: python yolo_view.py     끝내기: 영상 화면을 누른 뒤 q
# 들어 있는 함수
#   find : AI 가 찾은 것 가운데 원하는 물체 하나를 고릅니다
#   main : 영상을 한 장씩 읽고, 찾고, 보여 주기를 되풀이합니다
# ==============================================================
import time                      # 걸린 시간을 재는 도구
import cv2                       # 카메라와 화면을 다루는 도구(OpenCV)
from ultralytics import YOLO     # 물체를 찾는 AI

# ---- 기준값: 바꿔 볼 수 있는 값 ----
SOURCE = 0           # 카메라 번호
TARGET = "bottle"    # 찾을 물체(영어 이름)
MIN_SCORE = 0.5      # 이보다 점수가 낮으면 버림(0 ~ 1)


# [함수] find : 찾는 물체 가운데 점수가 가장 높은 것 하나를 고름
#   받는 값: result AI 가 사진 한 장에서 찾은 결과
#   돌려주는 값: (가로 위치, 점수) · 없으면 None
def find(result):
    best = None                              # 아직 고른 것이 없음
    for b in result.boxes:                   # 찾은 네모를 하나씩 봄
        name = result.names[int(b.cls[0])]   # 물체 이름
        score = float(b.conf[0])             # 점수: 1 에 가까울수록 확실함
        if name == TARGET and score >= MIN_SCORE:    # 찾는 이름이고 점수가 충분하면
            if best is None or score > best[1]:      # 처음이거나 더 점수가 높으면
                x1, y1, x2, y2 = b.xyxy[0].tolist()  # 네모의 왼쪽 위 · 오른쪽 아래 위치
                best = (int((x1 + x2) / 2), score)   # 네모의 가운데 x 와 점수를 기억
    return best


# [함수] main : 영상 한 장 읽기 → 찾기 → 보여 주기를 되풀이
def main():
    model = YOLO("yolo26n.pt")       # AI 준비 · 처음 한 번은 내려받음
    cap = cv2.VideoCapture(SOURCE)   # 카메라 열기
    last = None                      # 바로 앞 장에서 찾았는지 기억
    try:
        while True:                  # q 를 누를 때까지 되풀이
            ok, frame = cap.read()   # 사진 한 장 읽기: ok 는 성공했는지
            if not ok:               # 읽지 못하면
                print("카메라 번호와 USB 연결 확인")
                break                # 되풀이를 끝냄
            t = time.perf_counter()                  # 시작 시각
            result = model(frame, verbose=False)[0]  # AI 가 물체를 찾음
            ms = (time.perf_counter() - t) * 1000    # 걸린 시간(1000분의 1초)
            hit = find(result)       # 원하는 물체 고르기
            seen = hit is not None   # 찾았으면 True
            if seen != last:         # 앞 장과 달라졌을 때만 출력
                text = f"찾음 x={hit[0]} 점수={hit[1]:.2f}" if seen else "없음"
                print(f"{TARGET} {text} | 한 장 {ms:.0f} ms")
                last = seen
            cv2.imshow("yolo", result.plot())        # 네모를 그린 사진 보여 주기
            if cv2.waitKey(1) & 0xFF == ord("q"):    # q 를 눌렀으면
                break
    finally:                         # 어떻게 끝나든 꼭 실행
        cap.release()                # 카메라 돌려주기
        cv2.destroyAllWindows()      # 화면 창 닫기


if __name__ == "__main__":       # 이 파일을 직접 실행했을 때만
    main()                       #   main 을 시작
