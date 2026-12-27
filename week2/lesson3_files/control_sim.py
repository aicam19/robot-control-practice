# 제어 방법 비교 — 장비 없이 노트북에서 실행
# 벽까지 100cm 떨어진 곳에서 출발해 20cm 앞에 멈추는 계산

TARGET = 20      # 멈추고 싶은 거리(cm)
MAX = 20         # 가장 빠른 속도(cm/s)
DT = 0.1         # 한 번 반복하는 시간(초)
DELAY = 3        # 3번 전의 값을 봄 = 0.3초 늦음


def on_off(error):
    if error > 0:
        return MAX
    if error < 0:
        return -MAX
    return 0


def proportional(error, k):
    speed = k * error
    return max(-MAX, min(MAX, speed))


def run(rule, seconds=12):
    distance = 100.0
    log = [distance]
    for i in range(round(seconds / DT)):
        seen = log[max(0, len(log) - 1 - DELAY)]   # 늦게 도착한 값
        speed = rule(seen - TARGET)                # 판단
        distance -= speed * DT                     # 동작
        log.append(distance)
    return log


if __name__ == "__main__":
    a = run(on_off)
    b = run(lambda e: proportional(e, 1))
    c = run(lambda e: proportional(e, 6))
    print("시간  켜고끄기  비례 K=1  비례 K=6")
    for i in range(0, len(a), 10):
        print(f"{i * DT:4.0f}  {a[i]:8.1f}  {b[i]:8.1f}  {c[i]:8.1f}")
