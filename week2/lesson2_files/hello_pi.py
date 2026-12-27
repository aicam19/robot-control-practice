# 어느 컴퓨터에서 실행되는지 확인
import platform

print("컴퓨터 이름:", platform.node())
print("종류:", platform.system(), platform.machine())
print("Python:", platform.python_version())
