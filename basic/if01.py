# 조건문(선택 구조 - Choice Structure), if문
'''
if 조건식:  # 조건식뒤에 콜론으로 블럭을 만듬
    수행문  # 4칸 들여쓰기(인덴트)
'''

# 나이에 따른 입장 여부 판정
age = 15 # 15세 이상이면 입장가능


if age >= 15:
    print("입장 가능합니다.")

else: #age < 15
    print("입장할 수 없습니다.")


# 점수에 따른 합격 여부
점수 = 75 # 점수가 60이상이면 합격

if 점수 >= 60:
    print("합격")

else: #점수 < 60
    print("불합격")



# 자격증 취득(필기점수가 60이상이고, 실기점수 70이상이면 취득)
필기점수 = 60
실기점수 = 70

print('=' *30)

if (필기점수 >= 60 and 실기점수 >= 70):
    print("자격증 취득")

else: 
    print("자격증 미취득")

print('=' *30)

# 다중 조건문
'''
if 조건식1:
    수행문1
elif 조건식2:
    수행문2
else:
    수행문2(조건식1, 2 모두 False일때)
'''

# 신호등의 색상에 따른 분류
"""
signal = "노랑"

if signal == "빨강":
    print("멈추세요")
elif signal == "노랑":
    print("주의하세요!")
else:
    print("건너가세요!")
"""

# 입력을 받아서 출력
"""
signal = input("신호등의 색상 입력('빨강', '주황', '초록')")

if signal == "빨강":
    print("멈추세요")
elif signal == "주황":
    print("주의하세요!")
elif signal == "초록":
    print("건너가세요!")
else:
    print("신호등에 없는 색상입니다.")
"""



# 짝수, 홀수 판별
# 숫자 변수 선언 및 초기화(값을 저장)
number = int(input("숫자를 입력하세요 :"))


# 조건문 작성 (조건% 사용, 나머지 이용)
# 조건식: 숫자를 2로 나눈 나머지가 0과 같으면 "짝수", 아니면 "홀수"
"""
if number % 2 == 0:
    print("짝수")
else:
    print("홀수")
"""

# if number % 2 != 1:
#     print("짝수")

# if number % 2 == 0:
#     print("짝수")
# else:
#     print("홀수")


# if number % 2 == 1:
#     print("홀수")
# else:
#     print("짝수")






