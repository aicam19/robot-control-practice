# 웹캠 사진 한 장을 파일로 저장 — 화면 창을 띄우지 않음
# GitHub 위치: week3/remote_files/save_photo.py
import cv2

CAMERA = 0             # 안 되면 1 로 바꾸기
FILE = "photo.jpg"     # 저장할 파일 이름

cap = cv2.VideoCapture(CAMERA)
ok, frame = False, None
for i in range(20):    # 처음 몇 장은 어두워서 버림
    ok, frame = cap.read()
cap.release()          # 카메라 돌려주기

if ok:
    cv2.imwrite(FILE, frame)
    height, width = frame.shape[:2]
    print("저장:", FILE, width, "x", height)
else:
    print("사진을 받지 못함 — USB 연결과 CAMERA 번호 확인")
