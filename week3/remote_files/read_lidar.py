# ==============================================================
# 파일: week3/remote_files/read_lidar.py
# 목적: 라이다로 앞 · 왼쪽 · 뒤 · 오른쪽의 거리를 읽어 보여 줍니다.
#       거리만 읽습니다. 터틀봇을 움직이지 않습니다.
# 쓰는 곳: 터틀봇의 라즈베리파이 (터미널 2)
# 실행: python3 read_lidar.py   (도중에 끝내기: Ctrl + C)
# 먼저 할 일: 터미널 1 에서
#       ros2 launch turtlebot3_bringup robot.launch.py
# 들어 있는 함수
#   on_scan   : 라이다 값이 오면 저장해 둠
#   distance  : 한 방향에서 가장 가까운 거리를 찾음
#   wait_scan : 새 라이다 값이 올 때까지 기다림
#   main      : 전체 순서 — 준비, 읽기 되풀이, 끝내기
# ==============================================================
import math                     # 각도 계산에 쓰는 수학 도구
import time                     # 시간을 재고 기다리는 도구
import rclpy                    # 파이썬에서 ROS 2 를 쓰는 도구
from rclpy.qos import qos_profile_sensor_data   # 센서 값을 받을 때의 통신 설정
from sensor_msgs.msg import LaserScan           # 라이다 값의 형식

# ---- 기준값: 바꿔 볼 수 있는 숫자 ----
COUNT = 10     # 몇 번 읽을지
WAIT = 1       # 몇 초마다 읽을지
NEAR = 0.30    # 이보다 가까우면 "가까움" 표시(m)
HALF = 10      # 방향마다 양옆으로 볼 각도(도)
SIDES = {"앞": 0, "왼쪽": 90,
         "뒤": 180, "오른쪽": 270}   # 방향 이름과 각도(도)

last = None    # 가장 최근에 받은 라이다 값. 처음에는 없음


# [함수] on_scan : 라이다 값이 올 때마다 저절로 실행되어 저장해 둠
#   받는 값: msg — 라이다가 한 바퀴 돌며 잰 값
#   돌려주는 값: 없음
def on_scan(msg):
    global last       # 함수 밖에 있는 last 를 바꾸겠다는 표시
    last = msg        # 방금 온 값을 last 에 넣어 둠


# [함수] distance : 한 방향에서 가장 가까운 거리를 찾음
#   받는 값: msg — 라이다 값, center — 볼 방향(도)
#   돌려주는 값: 거리(m). 잰 값이 없으면 None
def distance(msg, center):
    good = []                                  # 쓸 수 있는 거리를 모을 목록
    for i, r in enumerate(msg.ranges):         # i: 순서, r: 그때 잰 거리
        # i 번째 값을 잰 각도를 계산해 도(degree)로 바꿈
        angle = math.degrees(msg.angle_min + i * msg.angle_increment)
        # 볼 방향과 몇 도 차이인지 계산(-180 ~ 180)
        gap = (angle - center + 180) % 360 - 180
        # 양옆 HALF 도 안이고, 제대로 잰 값이고, 5cm 보다 멀면
        if abs(gap) <= HALF and math.isfinite(r) and r > 0.05:
            good.append(r)                     #   목록에 넣음
    return min(good) if good else None         # 가장 작은 값을 돌려줌


# [함수] wait_scan : 새 라이다 값이 올 때까지 기다림
#   받는 값: node — ROS 2 에 연결된 프로그램, limit — 최대 몇 초
#   돌려주는 값: 새 라이다 값. limit 초가 지나도 없으면 None
def wait_scan(node, limit):
    global last
    last = None                                # 예전 값을 지움
    end = time.monotonic() + limit             # 그만 기다릴 시각
    # 값이 없고 시간이 남아 있는 동안 되풀이
    while last is None and time.monotonic() < end:
        rclpy.spin_once(node, timeout_sec=0.1) # 온 값이 있으면 on_scan 실행
    return last


# [함수] main : 전체 순서 — 준비, 읽기 되풀이, 끝내기
#   받는 값: 없음
#   돌려주는 값: 없음
def main():
    # ---- 준비 ----
    rclpy.init()                               # ROS 2 시작
    node = rclpy.create_node("read_lidar")     # 이 프로그램의 이름을 정함
    # scan 으로 오는 라이다 값을 받아 on_scan 에 넘기도록 정함
    node.create_subscription(
        LaserScan, "scan", on_scan, qos_profile_sensor_data)
    # ---- COUNT 번 읽어 보여 줌 ----
    for n in range(1, COUNT + 1):              # n 은 1 부터 COUNT 까지
        msg = wait_scan(node, 5)               # 새 값을 5초까지 기다림
        if msg is None:                        # 오지 않았으면
            print("라이다 값이 오지 않음 — 터미널 1 확인")
            break                              #   되풀이를 그만둠
        words = []                             # 한 줄에 보여 줄 글을 모음
        for name, center in SIDES.items():     # 네 방향을 하나씩 꺼냄
            d = distance(msg, center)          # 그 방향의 거리
            if d is None:                      # 잰 값이 없으면
                words.append(name + " 없음")
            else:                              # 있으면 거리와 표시를 붙임
                mark = "(가까움)" if d < NEAR else ""
                words.append(f"{name} {d:.2f}{mark}")   # .2f: 소수 둘째 자리까지
        print(n, "|", " | ".join(words))       # 모은 글을 | 로 이어서 보여 줌
        time.sleep(WAIT)                       # WAIT 초 동안 쉼
    # ---- 끝내기 ----
    print("끝")
    node.destroy_node()                        # 이 프로그램의 연결을 정리
    rclpy.shutdown()                           # ROS 2 끝내기


# ---- 이 파일을 직접 실행했을 때만 main 을 실행 ----
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:                  # Ctrl + C 를 누르면
        print("멈춤")
