# ==============================================================
# 파일: week3/remote_files/ask_jetson.py
# 목적: 라즈베리파이에 글을 한 번 보내고, 돌아온 답을
#       화면에 보여 줍니다.
# 쓰는 곳: Jetson
# 실행: python3 ask_jetson.py   (한 번 보내고 저절로 끝남)
# 먼저 할 일: 라즈베리파이에서 answer_pi.py 실행 · 아래 IP 고치기
# 함수 없이 위에서 아래로 한 번만 실행되는 짧은 프로그램입니다.
# ==============================================================
import platform                 # 장비의 이름을 알아내는 도구
import socket                   # Wi-Fi 로 글자를 주고받는 도구

# ---- 기준값: IP 는 꼭 고치기 ----
IP = "192.168.50.131"   # 라즈베리파이의 IP 로 바꾸기
PORT = 5006             # 통신 번호(포트). 고치지 않음
TEXT = "안녕하세요"     # 보낼 글 — 고쳐 볼 곳

# ---- 보내기 ----
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)   # 통신 준비
sock.settimeout(3)                      # 답을 3초까지만 기다리기로 정함
sock.sendto(TEXT.encode(), (IP, PORT))  # 글을 라즈베리파이로 보냄
print(platform.node(), "에서 보냄:", TEXT)

# ---- 답 기다리기 ----
try:
    data, sender = sock.recvfrom(1024)              # 답이 올 때까지 기다림
    print("답:", data.decode("utf-8", "replace"))   # 받은 것을 글자로 바꿔 보여 줌
except OSError:                                     # 3초 안에 답이 없으면
    print("답이 없음 — IP 주소와 answer_pi.py 실행 확인")
finally:                                            # 어떻게 끝나든 마지막에
    sock.close()                                    #   통신을 닫음
