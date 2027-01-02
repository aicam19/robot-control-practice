# ==============================================================
# 파일: week3/remote_files/save_photo.py
# 목적: 웹캠으로 사진 한 장을 찍어 파일로 저장합니다.
#       원격 접속에서는 영상 창이 열리지 않아 파일로 봅니다.
# 쓰는 곳: Jetson (웹캠을 Jetson 의 USB 에 연결)
# 실행: python3 save_photo.py   (끝나면 저절로 멈춤)
# 먼저 할 일: OpenCV 설치 확인
# 함수 없이 위에서 아래로 한 번만 실행되는 짧은 프로그램입니다.
# ==============================================================
import cv2                      # 카메라와 사진을 다루는 도구(OpenCV)

# ---- 기준값: 바꿔 볼 수 있는 값 ----
CAMERA = 0             # 카메라 번호. 안 되면 1 로 바꾸기
FILE = "photo.jpg"     # 저장할 파일 이름

# ---- 사진 찍기 ----
cap = cv2.VideoCapture(CAMERA)   # 카메라를 켬
ok, frame = False, None          # ok: 찍혔는지, frame: 사진. 처음에는 없음
for i in range(20):              # 20장을 찍어 마지막 장만 씀
    ok, frame = cap.read()       #   한 장 찍음(처음 몇 장은 어두울 수 있음)
cap.release()                    # 카메라를 끔 — 다른 프로그램이 쓸 수 있게

# ---- 저장하고 결과 보여 주기 ----
if ok:                                  # 사진이 찍혔으면
    cv2.imwrite(FILE, frame)            #   파일로 저장
    height, width = frame.shape[:2]     #   사진의 세로와 가로 크기를 꺼냄
    print("저장:", FILE, width, "x", height)
else:                                   # 찍히지 않았으면
    print("사진을 받지 못함 — USB 연결과 CAMERA 번호 확인")
