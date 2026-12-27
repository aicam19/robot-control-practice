# 값 보내기 — 감지하고 판단하는 쪽에서 실행
import json
import socket
import time

IP = "127.0.0.1"   # 받는 컴퓨터의 IP (127.0.0.1 = 내 컴퓨터)
PORT = 5005

sock = socket.socket(socket.AF_INET,
                     socket.SOCK_DGRAM)
for command in ["GO", "LEFT", "GO", "STOP", "GO"]:
    print("보냄:", command)
    for i in range(10):    # 0.1초마다 10번
        message = json.dumps({"command": command})
        sock.sendto(message.encode(), (IP, PORT))
        time.sleep(0.1)
print("보내기 끝 — 받는 쪽이 0.5초 뒤 STOP 이 되는지 보기")
sock.close()
