# Jetson 에서 실행 — 글자를 보내고 답을 기다림
# GitHub 위치: week3/remote_files/ask_jetson.py
import platform
import socket

IP = "192.168.50.131"   # 라즈베리파이의 IP 주소로 바꾸기
PORT = 5006
TEXT = "안녕하세요"        # 고쳐 볼 곳

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.settimeout(3)      # 3초까지 기다림
sock.sendto(TEXT.encode(), (IP, PORT))
print(platform.node(), "에서 보냄:", TEXT)
try:
    data, sender = sock.recvfrom(1024)
    print("답:", data.decode("utf-8", "replace"))
except OSError:
    print("답이 없음 — IP 주소와 answer_pi.py 실행 확인")
finally:
    sock.close()
