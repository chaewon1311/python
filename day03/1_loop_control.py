# 반복문 제어

# break
print('=== break ====')

# numers = [1,2,3,4,5]
numbers = list(range(1,6))
print(numbers)
print(len(numbers))

for num in numbers:
    print(num) # 전체를 반복
    
    if num == 3:
        print('3을 만나다')
        print('반복을 종료합니다.')
        break
        print('출력되지 않음')

print('======while과 break 예시 ======')
i = 0
while True:
    print(numbers[i])
    if numbers[i] == 3:
        print('3을 만나다')
        print('반복을 종료한다')
        break
    i += 1 # 증감식

print('== else ==')

# print(numbers)
# target = int(input('숫자를 입력해주세요 : '))

# # for num in numbers:
# #     print(num)
# #     if num == target:
# #         print(f'{target}을 찾았습니다.')
# #         break
# #     print(f'{target}을 찾지 못하다') # 차이 확인하기

# for num in numbers:
#     print(num)
#     if num == target:
#         print(f'{target}을 찾았습니다.')
#         break
# else:
#     print(f'{target}을 찾지 못하다')

# 반복이 break로 제어되지 않으면, 반복 완료 후 실행되는 명령

print('=== continue ===')

number = 0

while number < 10:
    number += 1 # 증감식의 위치

    if number % 2 == 0: # 짝수
        print('넘어가')
        continue
        print('실행되지 않음')
    
    print(number)
    # number += 1 증감식의 위치 확인

print('=== pass ====')

def solution(number):
    pass

# def solution(number): # pass 가 없는 경우
#     IndentationError: expected an indented block after function definition on line 72

for num in numbers:
    if num == 3:
        pass
    else:
        print('3이 아닙니다.')

