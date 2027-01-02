# ==============================================================
# 파일: week3/lesson2_files/send_test.py
# 목적: 카메라 없이 "go" 신호만 5초 동안 보내 봅니다.
#       정지 신호 없이 끝나므로, 신호가 끊기면 터틀봇이
#       스스로 멈추는지 확인할 수 있습니다.
# 쓰는 곳: 노트북
# 실행: python send_test.py
# 먼저 할 일: 라즈베리파이에서 drive_by_signal.py 실행 · 바퀴 띄우기
# 함수 없이 위에서 아래로 한 번만 실행되는 짧은 프로그램입니다.
# ==============================================================
import socket                   # Wi-Fi 로 글자를 주고받는 도구
import time                     # 시간을 재는 도구

# ---- 기준값: IP 와 TEAM 은 꼭 고치기 ----
IP = "192.168.50.131"   # 터틀봇(라즈베리파이)의 IP 주소로 바꾸기
TEAM = 31               # 조 번호 + 30 — 받는 쪽과 똑같이
PORT = 5007             # 신호를 보낼 포트(통신 번호) — 받는 쪽과 똑같이
SECONDS = 5             # 몇 초 동안 보낼지

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)   # 통신 준비
print("go 를 보내는 중:", IP)
end = time.monotonic() + SECONDS                     # 끝낼 시각 = 지금 + 5초
while time.monotonic() < end:                        # 그 시각이 될 때까지
    sock.sendto(f"{TEAM} go".encode(), (IP, PORT))   #   "31 go" 를 보냄
    time.sleep(0.1)                                  #   0.1초 쉬고 되풀이
sock.close()                                         # 통신 닫기
print("끝 — 0.5초 뒤 터틀봇이 스스로 멈추면 정상")
