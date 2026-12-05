# 객체지향언어의 꽃 - 클래스
# 클래스 - 데이터(속성) + 동작(기능)으로 구성된 자료형이다.

class Car:
    #생성자
    def __init__(self, color, model):
        self.color = color
        self.model = model

    #메서드
    def drive(self):
        print(f"{self.color} {self.model}가 자동차가 달린다.")




#객체(object) 생성
"""
car1 = Car("흰색", "Avante")
print(car1) #<__main__.Car object at 0x000001EAA6AF8980>
car1.drive()


car2 = Car("검정", "Sonata")
print(car1) #<__main__.Car object at 0x000001EAA6AF8980>
car2.drive()
"""

#객체 리스트
car_list = [
    Car("흰색", "Avante"),
    Car("검정", "Sonata"),
    Car("그레이", "volvo")
] 

for car in car_list:
    car.drive()

print("총 자동차 수: ", len(car_list)) #3















