# ==============================================================
# 파일: week3/lesson2_files/test_judge.py
# 목적: judge.py 의 판단이 맞는지 터틀봇 없이 시험합니다.
#       가짜 거리를 넣고, 나온 답과 미리 적어 둔 답을 비교합니다.
# 쓰는 곳: 노트북
# 실행: python test_judge.py
# 필요한 파일: judge.py (같은 폴더)
# 들어 있는 함수
#   put : 원하는 방향에 물건이 있는 가짜 방을 만들고 앞쪽 거리를 구합니다
# ==============================================================
import math                              # 각도 계산 도구
from judge import front_min, decide      # judge.py 에서 함수 두 개를 가져옴

STEP = math.radians(1)                   # 거리 값 사이의 각도: 1도
room = [2.0] * 360                       # 사방 360도가 모두 2 m 인 방


# [함수] put : 가짜 방의 앞쪽 거리를 구함
#   받는 값: d각도=거리 · 예: put(d0=0.2) 는 0도(정면)에 0.2 m
#   돌려주는 값: front_min 이 찾은 앞쪽 거리
def put(**at):                           # ** 는 이름=값 을 몇 개든 받는다는 뜻
    r = room[:]                          # 원래 방은 두고 복사본을 만듦
    for k, v in at.items():              # k 는 이름(d0), v 는 거리(0.2)
        r[int(k[1:])] = v                # d0 에서 d 를 떼고 0번 자리에 넣음
    return front_min(r, 0.0, STEP)


# ---- 시험 목록: 한 줄이 시험 하나 ----
CASES = [  # (이름, 나온 값, 맞는 값)
    ("앞이 비어 있으면 출발", decide(put(), False), True),
    ("정면 0.2 m 면 멈춤", decide(put(d0=0.2), True), False),
    ("오른쪽 앞 350도도 봄", decide(put(d350=0.2), True), False),
    ("옆 90도는 보지 않음", decide(put(d90=0.2), True), True),
    ("0 은 거리로 쓰지 않음", put(d0=0.0), 2.0),
    ("inf 는 거리로 쓰지 않음", put(d0=math.inf), 2.0),
    ("값이 하나도 없으면 멈춤", decide(front_min([], 0.0, STEP), True), False),
    ("0.35 m · 가던 중이면 계속", decide(0.35, True), True),
    ("0.35 m · 멈춰 있으면 대기", decide(0.35, False), False),
]

# ---- 시험 실행: 하나씩 비교하고 결과를 출력 ----
ok = 0                                   # 통과한 개수
for name, got, want in CASES:            # 이름 · 나온 값 · 맞는 값을 꺼냄
    good = got == want                   # 두 값이 같으면 True
    ok += good                           # True 는 1 로 더해짐
    print("통과" if good else "실패", "|", name, "" if good else f"→ {got}")
print(f"{ok} / {len(CASES)} 통과")        # 마지막 줄: 통과한 수 / 전체 수
