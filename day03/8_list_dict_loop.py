# 리스트, 딕셔너리, 반복문

names = ["kyle", "alex", "justin"]

#emumerate()
# items 매서드처럼 한번에 값을 받기 가능
for idx, name in enumerate(names):
    print(idx, name)

# 컴프리헨션

# 기본
# 컴프리헨션 쓰지 않았을 때
squares = []
for i in range(1, 6):
    squares.append(i ** 2)
print(squares)

# 리스트 컴프리헨션 사용
squares = [i **2 for i in range(1,6)]
print(squares)

# 조건문 추가
squares = []
for i in range(1, 6):
    if i % 2 == 0:
        squares.append(i ** 2)
print(squares)

squares = [i ** 2 for i in range(1,6) if i % 2 == 0]
print(squares)