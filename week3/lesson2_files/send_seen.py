# ==============================================================
# 파일: week3/lesson2_files/send_seen.py
# 목적: 웹캠에 정한 물체가 보이는 동안 터틀봇에 "go" 를 보내고,
#       보이지 않으면 "stop" 을 보냅니다.
# 쓰는 곳: 노트북(웹캠 연결)
# 실행: python send_seen.py     끝내기: 영상 화면을 누른 뒤 q
# 필요한 파일: yolo_view.py (같은 폴더 · 찾을 물체도 그 파일에서 고침)
# 먼저 할 일: 라즈베리파이에서 drive_by_signal.py 실행 · 바퀴 띄우기
# 들어 있는 함수
#   main : 사진 읽기 → 물체 찾기 → 신호 보내기를 되풀이합니다
# ==============================================================
import socket                                # Wi-Fi 로 글자를 주고받는 도구
import time                                  # 시간을 다루는 도구
import cv2                                   # 카메라와 화면을 다루는 도구(OpenCV)
from ultralytics import YOLO                 # 물체를 찾는 AI
from yolo_view import find, SOURCE, TARGET   # yolo_view.py 에서 가져옴

# ---- 기준값: IP 와 TEAM 은 꼭 고치기 ----
IP = "192.168.50.131"   # 터틀봇(라즈베리파이)의 IP 주소로 바꾸기
TEAM = 31               # 조 번호 + 30 — 받는 쪽과 똑같이
PORT = 5007             # 신호를 보낼 포트(통신 번호) — 받는 쪽과 똑같이
NEED = 3                # 몇 장 연속으로 보여야 go 인지


# [함수] main : 사진 읽기 → 물체 찾기 → 신호 보내기를 되풀이
def main():
    model = YOLO("yolo26n.pt")       # AI 준비
    cap = cv2.VideoCapture(SOURCE)   # 카메라 열기
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)   # 통신 준비
    count, last = 0, None            # 연속으로 본 장 수 · 바로 앞에 보낸 신호
    try:
        while True:                  # q 를 누를 때까지 되풀이
            ok, frame = cap.read()   # 사진 한 장 읽기: ok 는 성공했는지
            if not ok:               # 읽지 못하면
                print("카메라 번호와 USB 연결 확인")
                break                # 되풀이를 끝냄
            result = model(frame, verbose=False)[0]          # AI 가 물체를 찾음
            count = count + 1 if find(result) else 0         # 보이면 1 더하고, 안 보이면 0 부터
            word = "go" if count >= NEED else "stop"         # 세 장 연속 보였으면 go
            sock.sendto(f"{TEAM} {word}".encode(), (IP, PORT))   # "31 go" 처럼 보냄
            if word != last:         # 신호가 바뀔 때만
                print(TARGET, "→", word)                     #   화면에 출력
                last = word
            cv2.imshow("send", result.plot())                # 네모를 그린 사진 보여 주기
            if cv2.waitKey(1) & 0xFF == ord("q"):            # q 를 눌렀으면
                break
    except KeyboardInterrupt:        # Ctrl+C 를 누르면
        pass                         #   오류 글 없이 넘어감
    finally:                         # 어떻게 끝나든 꼭 실행
        for _ in range(5):           #   정지 신호를 다섯 번 보냄
            sock.sendto(f"{TEAM} stop".encode(), (IP, PORT))
            time.sleep(0.05)
        sock.close()                 #   통신 닫기
        cap.release()                #   카메라 돌려주기
        cv2.destroyAllWindows()      #   화면 창 닫기


if __name__ == "__main__":       # 이 파일을 직접 실행했을 때만
    main()                       #   main 을 시작
