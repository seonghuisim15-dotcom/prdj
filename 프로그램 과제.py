import random
class Car:
    def __init__(self, name):
        self.name = name
red_car = Car("red car")
blue_car = Car("blue car")
green_car = Car("green car")
cars = [red_car, blue_car, green_car]
print("어떤 차가 1등할지 입력해주세요!")
user_choice = input("(red car, blue car, green car 중 입력): ").strip().lower()
winner = random.choice(cars)
print(f"\n경주 결과! 1등은 '{winner.name}' 입니다!")
if user_choice == winner.name:
    print("축하합니다! 1등 차를 맞추셨습니다!")
else:
    print("아쉽네요! 당신의 차는 1등이 아닙니다.")