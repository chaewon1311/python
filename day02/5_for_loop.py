# 반복문
# 1. for 문 : 반복 횟수가 정해져 있는 경우

# 기본 사용법
# foe 변수 in 컨테이너:
    # 반복 코드

# # 간단 질문
# for i in True:
#     print('정답입니다.') # 순회 할 수 없는 것들은 올 수가 없다
# # TypeError: 'bool' object is not iterable

# for 1 in 5: # 에러 발생
    # print('5번 반복합니다.')

# 1. 리스트 순회
names = ['jun','kyle', 'alex', 'ken']

for name in names:
    print(f'안녕하세요 {name}님')


# 반복횟수는?
print(len(names))


# 2. 문자열 순회
subject = 'python'
print(len(subject))

for character in subject:
    print(character)


# 3. 조건문 활용
numbers = list(range(1,11))
print(numbers)

for number in numbers:
    if number % 2 == 0:
        print(f"{number}는 짝수입니다.")
    else:
        print(f'{number}는 홀수입니다.')

# 간단 질문
print(number) # 정답 : 10

# 인덱스 순회
numbers = [1,2,3,4,5]
# for i in range(numbers)

for i in range(len(numbers)):
    print(numbers[i])

# 실제로 같은 결과를 출력합니다.
for num in numbers:
    print(num)


# 위치와 값을 같이 보아야 하는 경우에 인덱스 순회를 주로 사용한다.