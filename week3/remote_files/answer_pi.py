# 라즈베리파이에서 먼저 실행 — 글자를 받아 답을 보냄 · Ctrl+C 로 끝내기
# GitHub 위치: week3/remote_files/answer_pi.py
import platform
import socket

PORT = 5006
ANSWER = "잘 받았습니다"     # 고쳐 볼 곳

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("0.0.0.0", PORT))
print(platform.node(), "에서 기다리는 중")
try:
    while True:
        data, sender = sock.recvfrom(1024)
        text = data.decode("utf-8", "replace")
        print("받음:", text)
        answer = platform.node() + ": " + ANSWER
        sock.sendto(answer.encode(), sender)
except KeyboardInterrupt:
    print("끝")
finally:
    sock.close()
