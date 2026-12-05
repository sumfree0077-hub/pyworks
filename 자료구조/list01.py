floor = 9 # 변수
print (floor)
floors = [3, 5, 9]
# 리스트
print(floors[2]) #9
# 리스트의 요소로 4를 추가
#floors. append(4) #맨 뒤에 추가
#print(floors) #[3, 5, 9, 4]

floors.insert(1, 4)
print(floors) #[3, 4, 5, 9] - 객체 출력

#for문 사용 - 전체 출력
for floor in floors:
    print(floor, end='  ')
print("=============")

# 빈 리스트 생성
result = [] # 빈 리스트 

result.append("가위")
result.append("바위")
result.append("보")
print(result)