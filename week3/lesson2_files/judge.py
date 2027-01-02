# ==============================================================
# 파일: week3/lesson2_files/judge.py
# 목적: 라이다가 잰 거리를 보고 「가도 되는지, 멈춰야 하는지」를 정합니다.
#       정하기만 하고 터틀봇을 움직이지는 않습니다.
# 쓰는 곳: 노트북(시험할 때) · 라즈베리파이(달릴 때)
# 실행: 직접 실행하지 않습니다. test_judge.py 와 front_stop.py 가 불러서 씁니다.
# 들어 있는 함수
#   front_min : 앞쪽에서 가장 가까운 거리를 찾습니다
#   decide    : 그 거리로 갈지 멈출지 정합니다
# ==============================================================
import math      # 각도 계산에 쓰는 파이썬 기본 도구

# ---- 기준값: 바꿔 볼 수 있는 숫자 ----
STOP = 0.30      # 이보다 가까우면 멈춤(m · 라이다에서 잰 거리)
GO = 0.40        # 이보다 멀어지면 다시 출발(m) · STOP 보다 커야 함
HALF = 20        # 앞쪽으로 볼 각도: 왼쪽 20도 ~ 오른쪽 20도


# [함수] front_min : 앞쪽에서 가장 가까운 거리를 찾음
#   받는 값: ranges 잰 거리들(m) · angle_min 첫 값의 각도 · step 값 사이의 각도
#   돌려주는 값: 가장 가까운 거리(m) · 쓸 값이 없으면 None(값 없음)
def front_min(ranges, angle_min, step):
    good = []                            # 쓸 수 있는 거리를 모을 빈 목록
    for i, r in enumerate(ranges):       # 하나씩 꺼냄: i 는 순서, r 은 거리
        a = angle_min + i * step         # 이 거리를 잰 방향(라디안)
        a = math.atan2(math.sin(a), math.cos(a))   # 방향을 -180 ~ 180도로 맞춤
        ok = math.isfinite(r) and r > 0.05         # 정상 숫자이고 5cm 보다 먼가
        if ok and abs(math.degrees(a)) <= HALF:    # 정상이고 앞쪽 20도 안이면
            good.append(r)               # 목록에 넣음
    return min(good) if good else None   # 가장 작은 거리. 목록이 비었으면 None


# [함수] decide : 갈지(True) 멈출지(False) 정함
#   받는 값: distance 앞쪽 거리(m) · moving 지금 가는 중이면 True
#   돌려주는 값: True 는 가기 · False 는 멈추기
def decide(distance, moving):
    if distance is None:        # 거리를 모르면
        return False            #   멈춤
    if distance < STOP:         # 0.30 m 보다 가까우면
        return False            #   멈춤
    if distance > GO:           # 0.40 m 보다 멀면
        return True             #   가기
    return moving               # 그 사이면 하던 대로(가던 중이면 계속 가기)
