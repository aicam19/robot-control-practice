# 값 받기 — 움직이는 쪽에서 먼저 실행 · Ctrl+C 로 끝내기
import json
import socket

PORT = 5005
TIMEOUT = 0.5      # 이 시간(초) 동안 값이 없으면 멈춤

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("0.0.0.0", PORT))
sock.settimeout(TIMEOUT)
command = "STOP"
print("기다리는 중:", command)
try:
    while True:
        try:
            data, addr = sock.recvfrom(1024)
            new = json.loads(data)["command"]
        except socket.timeout:
            new = "STOP"    # 값이 끊기면 멈춤
        except (ValueError, KeyError, TypeError):
            new = "STOP"    # 잘못된 값이면 멈춤
        if new != command:
            command = new
            # 여기서 장치를 움직임
            print("명령:", command)
except KeyboardInterrupt:
    pass
finally:
    print("끝: STOP")                  # 여기서 장치를 멈춤
    sock.close()
