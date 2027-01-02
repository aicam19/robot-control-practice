# ==============================================================
# 파일: week3/remote_files/check_device.py
# 목적: 이 프로그램이 지금 어느 장비에서 실행되는지 확인합니다.
#       장비 이름과 온도를 화면에 보여 줍니다.
# 쓰는 곳: 라즈베리파이 또는 Jetson
# 실행: python3 check_device.py   (끝나면 저절로 멈춤)
# 필요한 파일: 없음
# 들어 있는 함수
#   temperature : 장비의 온도를 한 번 읽음
# ==============================================================
import glob                     # 이름이 비슷한 파일을 찾는 도구
import platform                 # 장비의 이름과 종류를 알아내는 도구
import time                     # 시간을 재고 기다리는 도구

# ---- 기준값: 바꿔 볼 수 있는 숫자 ----
COUNT = 3      # 몇 번 잴지
WAIT = 1       # 몇 초마다 잴지


# [함수] temperature : 장비의 온도를 한 번 읽음
#   받는 값: 없음
#   돌려주는 값: 온도(도). 읽을 수 없으면 None(값이 없음)
def temperature():
    # 리눅스는 온도를 파일에 적어 둠. 그 파일들을 찾아 하나씩 꺼냄
    for name in sorted(glob.glob("/sys/class/thermal/thermal_zone*/temp")):
        try:                                       # 오류가 날 수 있는 일을 해 봄
            return int(open(name).read()) / 1000   # 47200 을 47.2 로 바꿔 돌려줌
        except (OSError, ValueError):              # 읽지 못했으면
            continue                               #   다음 파일로 넘어감
    return None                                    # 모두 못 읽었으면 "값이 없음"


# ---- 여기부터 실행: 장비 정보를 보여 줌 ----
print("장비 이름:", platform.node())
print("종류:", platform.system(), platform.machine())
print("Python:", platform.python_version())

# ---- 온도를 COUNT 번 재서 보여 줌 ----
for i in range(COUNT):                    # i 는 0, 1, 2 로 바뀜
    value = temperature()                 # 위의 함수를 실행해 온도를 받음
    if value is None:                     # 온도를 읽지 못했으면
        print(i + 1, "번째 온도: 읽을 수 없음")
    else:                                 # 읽었으면 소수 첫째 자리까지
        print(i + 1, "번째 온도:", round(value, 1), "도")
    time.sleep(WAIT)                      # WAIT 초 동안 쉼
print("끝")
