# ==============================================================
# 파일: week3/remote_files/answer_pi.py
# 목적: 다른 장비가 보낸 글을 받아 화면에 보여 주고,
#       보낸 장비에 답을 돌려보냅니다.
# 쓰는 곳: 라즈베리파이 — ask_jetson.py 보다 먼저 실행
# 실행: python3 answer_pi.py   (끝내기: Ctrl + C)
# 필요한 파일: 없음. 상대 장비에서는 ask_jetson.py 를 실행
# 함수 없이 위에서 아래로 실행되고, 끌 때까지 되풀이합니다.
# ==============================================================
import platform                 # 장비의 이름을 알아내는 도구
import socket                   # Wi-Fi 로 글자를 주고받는 도구

# ---- 기준값: 바꿔 볼 수 있는 값 ----
PORT = 5006                  # 글을 받을 포트(통신 번호) — 보내는 쪽과 똑같이
ANSWER = "잘 받았습니다"     # 돌려보낼 답 — 고쳐 볼 곳

# ---- 받을 준비 ----
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)   # 통신 준비
sock.bind(("0.0.0.0", PORT))       # 이 포트로 오는 글을 모두 받겠다고 정함
print(platform.node(), "에서 기다리는 중")

# ---- 받고 답하기를 되풀이 ----
try:
    while True:                                      # 끌 때까지 되풀이
        data, sender = sock.recvfrom(1024)           # 글이 올 때까지 기다림
        text = data.decode("utf-8", "replace")       # 받은 것을 글자로 바꿈
        print("받음:", text)
        answer = platform.node() + ": " + ANSWER     # 장비 이름을 붙인 답
        sock.sendto(answer.encode(), sender)         # 보낸 장비로 답을 보냄
except KeyboardInterrupt:                            # Ctrl + C 를 누르면
    print("끝")
finally:                                             # 어떻게 끝나든 마지막에
    sock.close()                                     #   통신을 닫음
