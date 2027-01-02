# 라이다로 앞 · 왼쪽 · 뒤 · 오른쪽 거리 읽기 — 터틀봇을 움직이지 않음
# GitHub 위치: week3/remote_files/read_lidar.py
# 먼저 다른 터미널에서: ros2 launch turtlebot3_bringup robot.launch.py
import math
import time
import rclpy
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import LaserScan

COUNT = 10     # 몇 번 읽을지
WAIT = 1       # 몇 초마다 읽을지
NEAR = 0.30    # 이보다 가까우면 "가까움" 표시(m)
HALF = 10      # 방향마다 양옆으로 볼 각도(도)
SIDES = {"앞": 0, "왼쪽": 90,
         "뒤": 180, "오른쪽": 270}

last = None    # 가장 최근에 받은 라이다 값


def on_scan(msg):
    # 라이다 값이 올 때마다 저절로 실행됨
    global last
    last = msg


def distance(msg, center):
    # center 도 방향에서 가장 가까운 거리(m). 없으면 None
    good = []
    for i, r in enumerate(msg.ranges):
        angle = math.degrees(msg.angle_min + i * msg.angle_increment)
        gap = (angle - center + 180) % 360 - 180
        if abs(gap) <= HALF and math.isfinite(r) and r > 0.05:
            good.append(r)
    return min(good) if good else None


def wait_scan(node, limit):
    # 새 값이 올 때까지 기다림. limit 초가 지나면 None
    global last
    last = None
    end = time.monotonic() + limit
    while last is None and time.monotonic() < end:
        rclpy.spin_once(node, timeout_sec=0.1)
    return last


def main():
    rclpy.init()
    node = rclpy.create_node("read_lidar")
    node.create_subscription(
        LaserScan, "scan", on_scan, qos_profile_sensor_data)
    for n in range(1, COUNT + 1):
        msg = wait_scan(node, 5)
        if msg is None:
            print("라이다 값이 오지 않음 — 터미널 1 확인")
            break
        words = []
        for name, center in SIDES.items():
            d = distance(msg, center)
            if d is None:
                words.append(name + " 없음")
            else:
                mark = "(가까움)" if d < NEAR else ""
                words.append(f"{name} {d:.2f}{mark}")
        print(n, "|", " | ".join(words))
        time.sleep(WAIT)
    print("끝")
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("멈춤")
