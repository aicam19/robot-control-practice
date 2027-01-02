# 지금 어느 장비에서 실행되는지 확인
# GitHub 위치: week3/remote_files/check_device.py
import glob
import platform
import time

COUNT = 3      # 몇 번 잴지
WAIT = 1       # 몇 초마다 잴지


def temperature():
    # 온도 파일을 읽음. 읽을 수 없으면 None
    for name in sorted(glob.glob("/sys/class/thermal/thermal_zone*/temp")):
        try:
            return int(open(name).read()) / 1000
        except (OSError, ValueError):
            continue
    return None


print("장비 이름:", platform.node())
print("종류:", platform.system(), platform.machine())
print("Python:", platform.python_version())
for i in range(COUNT):
    value = temperature()
    if value is None:
        print(i + 1, "번째 온도: 읽을 수 없음")
    else:
        print(i + 1, "번째 온도:", round(value, 1), "도")
    time.sleep(WAIT)
print("끝")
