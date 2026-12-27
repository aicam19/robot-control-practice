# 색으로 방향 정하기 — 화면을 누른 뒤 q = 끝내기
import cv2

CAMERA = 0
LOW, HIGH = (100, 120, 60), (130, 255, 255)   # 파란색 범위(HSV)
MIN_AREA = 1500    # 이보다 작으면 없는 것으로 봄
CENTER = 60        # 가운데로 인정하는 폭(픽셀)


def find_color(frame):    # 감지
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, LOW, HIGH)
    shapes, _ = cv2.findContours(
        mask, cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE)
    if not shapes:
        return None
    big = max(shapes, key=cv2.contourArea)
    if cv2.contourArea(big) < MIN_AREA:
        return None
    x, y, w, h = cv2.boundingRect(big)
    return x + w // 2


def decide(x, width):     # 판단
    if x is None:
        return "STOP"
    error = x - width // 2
    if error < -CENTER:
        return "LEFT"
    if error > CENTER:
        return "RIGHT"
    return "GO"


def main():
    cap = cv2.VideoCapture(CAMERA)
    last = None
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                print("카메라 번호와 USB 연결 확인")
                break
            command = decide(find_color(frame), frame.shape[1])
            if command != last:
                print(command)                # 동작: 여기서 장치에 명령
                last = command
            cv2.putText(frame, command, (20, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)
            cv2.imshow("color", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
