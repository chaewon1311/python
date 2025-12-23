# 문자열 포맷과 시간 변환

minutes = int(input('시간(분을 입력해주세요: )'))


# print(f"{minutes // 60}시간{minutes % 60}분")

# answer = ""

# print(answer) # 2시간15분

hour = minutes // 60
minutes = minutes % 60

answer = ""
print(answer) # 빈 문자열도 문자열이다
print(type(answer))


if hour> 0:
    answer += f'{hour}시간' # + 연산 열결

if minutes > 0:
    answer += f'{minutes}분' # 복합 연산

print(answer) #2시간15분
