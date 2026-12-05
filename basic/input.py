# 입력 처리 - input(입력할 내용)
"""
print("이름을 입력하세요")
name = input() # 사용자 입력
print(name)
"""
"""
name = input("이름을 입력하세요:")
print(name)
"""

# number = input("숫자를 입력하세요: ")
# # print(type(number)) # '50', <class 'str'>
# # print(int(number)) # int(문자) - 문자를 숫자로 변환
# print(int(number) + 1)



# 사각형의 넓이 계산 (넓이 = 가로길이 x 세로길이)
# width = 4.3
# height = 5.6

# 정수로 할 때 
# width = int(input("가로 입력: "))
# height = int(input("세로 입력: "))

# 실수로 할 때
width = float(input("가로 입력: "))
height = float(input("세로 입력: "))

# 계산
area = width * height

#출력
print(f"넓이: {area}cm")






