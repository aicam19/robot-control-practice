# ==============================================================
# 파일: week3/lesson2_files/drive_by_signal.py
# 목적: 노트북이 보내는 "go" 신호를 받는 동안만 터틀봇이 천천히 달립니다.
#       신호가 끊기거나, 앞이 막히거나, 라이다 값이 없으면 멈춥니다.
# 쓰는 곳: 터틀봇의 라즈베리파이
# 실행: python3 drive_by_signal.py     끝내기: Ctrl+C
# 필요한 파일: front_stop.py · judge.py (같은 폴더)
# 먼저 할 일: 다른 터미널에서 bringup 실행 · 처음에는 바퀴를 띄우기
# 들어 있는 것
#   choose      : 신호와 거리를 보고 달릴지 정합니다
#   SignalDrive : front_stop.py 의 묶음에 신호 받기를 더한 것(class)
#   main        : 프로그램의 시작과 끝
# ==============================================================
import signal                            # 창이 닫히는 것을 알아채는 도구
import socket                            # Wi-Fi 로 글자를 주고받는 도구
import time                              # 시간을 재는 도구
import rclpy                             # 파이썬에서 ROS 2 를 쓰는 도구
from rclpy.signals import SignalHandlerOptions   # Ctrl+C 를 누가 처리할지 정함
from front_stop import FrontStop, quit_now, SPEED, TIMEOUT   # front_stop.py 에서 가져옴
from judge import decide                 # judge.py 의 판단 함수

# ---- 기준값: TEAM 은 꼭 고치기 ----
TEAM = 31        # 조 번호 + 30 — 보내는 쪽과 똑같이
PORT = 5007      # 신호를 받는 포트(통신 번호) — 보내는 쪽과 똑같이
WAIT = 0.5       # 이 시간 동안 신호가 없으면 멈춤(초)


# [함수] choose : 달릴지와 그 이유를 정함 · 하나라도 이상하면 멈춤
#   받는 값: word 마지막 신호 · signal_age 신호를 받은 뒤 지난 시간(초)
#            distance 앞쪽 거리(m) · moving 가는 중이면 True
#   돌려주는 값: (달리면 True, 이유)
def choose(word, signal_age, distance, moving):
    if signal_age > WAIT:                # 0.5초 넘게 신호가 없으면
        return False, "신호가 없음"
    if word != "go":                     # 마지막 신호가 go 가 아니면
        return False, "정지 신호"
    if distance is None:                 # 라이다 값이 없으면
        return False, "라이다 값이 없음"
    if not decide(distance, moving):     # 앞이 가까우면
        return False, "앞이 막힘"
    return True, "출발 신호"              # 모두 괜찮으면 달림


# [묶음] SignalDrive : FrontStop 을 이어받아 신호 받기를 더함
#   라이다 읽기(on_scan)와 속도 보내기(send)는 FrontStop 의 것을 그대로 씀
class SignalDrive(FrontStop):

    # [함수] __init__ : 처음 한 번 실행되는 준비
    def __init__(self):
        super().__init__()               # FrontStop 의 준비를 먼저 함
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)   # 통신 준비
        self.sock.bind(("0.0.0.0", PORT))    # 5007번 포트에서 신호를 기다림
        self.sock.setblocking(False)     # 신호가 없어도 멈춰 서서 기다리지 않음
        # 기억할 값: 마지막 신호 · 신호를 받은 시각 · 멈추거나 달리는 이유
        self.word, self.heard, self.reason = "stop", 0.0, ""

    # [함수] read_signal : 쌓인 신호를 모두 읽고 마지막 것만 기억
    def read_signal(self):
        while True:
            try:
                data = self.sock.recv(64)    # 신호 하나 읽기
            except OSError:              # 더 읽을 신호가 없으면
                return                   #   끝냄
            part = data.decode("utf-8", "replace").split()   # "31 go" → ["31", "go"]
            if len(part) == 2 and part[0] == str(TEAM):      # 내 조의 신호일 때만
                self.word, self.heard = part[1], time.monotonic()   # 신호와 시각을 기억

    # [함수] on_timer : 0.1초마다 실행 · 신호 읽기 → 판단 → 속도 보내기
    def on_timer(self):
        self.read_signal()
        now = time.monotonic()           # 지금 시각
        # 라이다 값이 0.5초 안에 왔으면 그 거리를, 아니면 None 을 씀
        d = self.distance if now - self.seen <= TIMEOUT else None
        go, reason = choose(             # 달릴지와 이유를 함께 받음
            self.word, now - self.heard, d, self.moving)
        if (go, reason) != (self.moving, self.reason):   # 달라졌을 때만 출력
            print("출발" if go else "멈춤", "—", reason)
        self.moving, self.reason = go, reason            # 이번 결과를 기억
        self.send(SPEED if go else 0.0)  # 달리면 0.05, 멈추면 0 을 보냄


# [함수] main : 프로그램의 시작 · 준비 → 계속 실행 → 끝낼 때 속도 0
def main():
    signal.signal(signal.SIGHUP, quit_now)    # 터미널이 닫히면 quit_now 실행
    signal.signal(signal.SIGTERM, quit_now)   # 종료 요청이 와도 quit_now 실행
    rclpy.init(                               # ROS 2 시작 · Ctrl+C 는 아래에서 직접 처리
        signal_handler_options=SignalHandlerOptions.NO)
    node = SignalDrive()
    print("신호를 기다리는 중 — 조", TEAM)
    try:                                      # 아래를 실행하다가
        rclpy.spin(node)                      #   끝낼 때까지 계속 돌림
    except KeyboardInterrupt:                 # Ctrl+C 를 누르면
        pass                                  #   오류 글 없이 넘어감
    finally:                                  # 어떻게 끝나든 꼭 실행
        for _ in range(5):                    #   속도 0 을 다섯 번 보냄
            node.send(0.0)
            time.sleep(0.05)
        node.sock.close()                     #   통신 닫기
        node.destroy_node()                   #   프로그램 정리
        rclpy.shutdown()                      #   ROS 2 끝내기


if __name__ == "__main__":       # 이 파일을 직접 실행했을 때만
    main()                       #   main 을 시작
