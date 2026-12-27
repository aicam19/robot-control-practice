# 웹캠 첫 동작 — 화면 창에서 s = 사진 저장, q = 끝내기
import cv2

CAMERA = 0    # 다른 카메라가 나오면 1 로 바꾸기

cap = cv2.VideoCapture(CAMERA)
try:
    while True:
        ok, frame = cap.read()  # 사진 한 장 받기
        if not ok:
            print("카메라 번호와 USB 연결 확인")
            break
        cv2.imshow("camera", frame)
        key = cv2.waitKey(1) & 0xFF
        if key == ord("s"):
            cv2.imwrite("photo.png", frame)
            print("저장: photo.png")
        if key == ord("q"):
            break
finally:
    cap.release()    # 카메라 돌려주기
    cv2.destroyAllWindows()
