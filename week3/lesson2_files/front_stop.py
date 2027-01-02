# ==============================================================
# 파일: week3/lesson2_files/front_stop.py
# 목적: 터틀봇이 천천히 앞으로 가다가 앞이 막히면 멈춥니다.
#       라이다 값이 끊기거나 프로그램을 끝낼 때도 멈춥니다.
# 쓰는 곳: 터틀봇3 버거의 라즈베리파이 · ROS 2 Humble
# 실행: python3 front_stop.py     끝내기: Ctrl+C
# 필요한 파일: judge.py (같은 폴더)
# 먼저 할 일: 다른 터미널에서 bringup 실행 · 처음에는 바퀴를 띄우기
# 들어 있는 것
#   FrontStop : 값을 받고, 판단하고, 속도를 보내는 묶음(class)
#   quit_now  : 창이 닫힐 때 Ctrl+C 를 누른 것처럼 끝냅니다
#   main      : 프로그램의 시작과 끝
# ==============================================================
import signal                            # 창이 닫히는 것을 알아채는 도구
import time                              # 시간을 재는 도구
import rclpy                             # 파이썬에서 ROS 2 를 쓰는 도구
from rclpy.node import Node              # ROS 2 프로그램의 기본 틀
from rclpy.qos import qos_profile_sensor_data    # 센서 값을 받을 때 쓰는 통신 설정
from rclpy.signals import SignalHandlerOptions   # Ctrl+C 를 누가 처리할지 정함
from geometry_msgs.msg import Twist      # 속도 값의 형식
from sensor_msgs.msg import LaserScan    # 라이다 값의 형식
from judge import front_min, decide      # judge.py 의 판단 함수 두 개

# ---- 기준값: 바꿔 볼 수 있는 숫자 ----
SPEED = 0.05     # 처음에는 천천히(m/s) · 버거 최고 0.22
TIMEOUT = 0.5    # 이 시간 동안 라이다 값이 없으면 멈춤(초)


# [묶음] FrontStop : 라이다 값을 받아 갈지 멈출지 정하고 속도를 보냄
#   self 는 이 묶음이 기억하는 값과 함수를 가리킴
class FrontStop(Node):

    # [함수] __init__ : 처음 한 번 실행되는 준비
    def __init__(self):
        super().__init__("front_stop")   # ROS 2 에 알릴 이름
        self.pub = self.create_publisher(Twist, "cmd_vel", 10)   # 속도를 보내는 통로
        self.create_subscription(        # 라이다 값이 오면 on_scan 을 실행
            LaserScan, "scan", self.on_scan, qos_profile_sensor_data)
        self.create_timer(0.1, self.on_timer)    # 0.1초마다 on_timer 를 실행
        # 기억할 값: 앞쪽 거리 · 마지막으로 값을 받은 시각 · 가는 중인지
        self.distance, self.seen, self.moving = None, 0.0, False

    # [함수] on_scan : 라이다 값이 올 때마다 저절로 실행
    #   받는 값: m 라이다가 보낸 값 한 묶음
    def on_scan(self, m):
        self.distance = front_min(m.ranges, m.angle_min, m.angle_increment)
        self.seen = time.monotonic()     # 받은 시각을 기억

    # [함수] on_timer : 0.1초마다 실행 · 판단하고 속도를 보냄
    def on_timer(self):
        age = time.monotonic() - self.seen   # 마지막 값을 받은 뒤 지난 시간(초)
        d = self.distance                # 기억해 둔 앞쪽 거리
        if age > TIMEOUT:                # 0.5초 넘게 값이 없으면
            d = None                     #   거리를 모르는 것으로 함
        go = decide(d, self.moving)      # 갈지(True) 멈출지(False) 정함
        if go != self.moving:            # 아까와 달라졌을 때만
            print("출발" if go else "멈춤", d)   # 화면에 알림
        self.moving = go                 # 이번 결과를 기억
        self.send(SPEED if go else 0.0)  # 가면 0.05, 멈추면 0 을 보냄

    # [함수] send : 속도를 보냄
    #   받는 값: v 앞으로 가는 속도(m/s) · 0.0 이면 멈춤
    def send(self, v):
        t = Twist()                      # 속도 값을 새로 만듦(처음 값은 모두 0)
        t.linear.x = v                   # 앞뒤 속도를 v 로 정함
        self.pub.publish(t)              # 바퀴 쪽으로 보냄


# [함수] quit_now : 창이 닫히거나 종료 요청이 오면 실행
#   Ctrl+C 를 누른 것과 똑같이 만들어 main 의 finally 로 보냄
def quit_now(*_):
    raise KeyboardInterrupt


# [함수] main : 프로그램의 시작 · 준비 → 계속 실행 → 끝낼 때 속도 0
def main():
    signal.signal(signal.SIGHUP, quit_now)    # 터미널이 닫히면 quit_now 실행
    signal.signal(signal.SIGTERM, quit_now)   # 종료 요청이 와도 quit_now 실행
    rclpy.init(                               # ROS 2 시작 · Ctrl+C 는 아래에서 직접 처리
        signal_handler_options=SignalHandlerOptions.NO)
    node = FrontStop()                        # 위의 묶음으로 프로그램을 하나 만듦
    try:                                      # 아래를 실행하다가
        rclpy.spin(node)                      #   끝낼 때까지 계속 돌림
    except KeyboardInterrupt:                 # Ctrl+C 를 누르면
        pass                                  #   오류 글 없이 넘어감
    finally:                                  # 어떻게 끝나든 꼭 실행
        for _ in range(5):                    #   다섯 번 되풀이
            node.send(0.0)                    #   속도 0 보내기
            time.sleep(0.05)                  #   0.05초 쉬기
        node.destroy_node()                   #   프로그램 정리
        rclpy.shutdown()                      #   ROS 2 끝내기


if __name__ == "__main__":       # 이 파일을 직접 실행했을 때만
    main()                       #   main 을 시작
