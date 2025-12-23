# 후보가 없는 반장선거 
# 표가 발생하면, 자동 입후보 되는 구조

votes = ['짱구','짱구','수지','짱구','훈이','맹구','짱구',
        '수지','수지','수지','짱구','유리','철수']

# 누가 반장이 될까요?

vote_count = {}

for vote in votes:
    if vote not in vote_count:
        vote_count[vote] = 1
    else:
        vote_count[vote] += 1

print(vote_count)

# 최대 득표 인원 찾기 (동점 없을 때)
max_counts = 0  # 초기값 충분히 작게 세팅
max_name = ""  # 문자열 초기값 세팅 / 없어도 된다

for k,v in vote_count.items():
    print(v, max_counts)
    if v > max_counts:
        max_counts = v
        max_name = k

print(f'반장은 {max_counts} 득표한 {max_name}입니다')

# 최대 득표 인원 찾기 (동점 있을 때)
max_counts = 0  # 초기값 충분히 작게 세팅
max_name = [] # 최대 득표자를 어떻게 저장할 것이냐 > 여러 이름 저장 가능한 자료구죠 list

for k,v in vote_count.items():
    print(v, max_counts)
    if v > max_counts:
        max_counts = v
        max_name.append(k)  # 최대득표 인원 저장을 위한 리스트가 먼저 만들어져 있어야 함

if len(max_name)>1:
    print('재투표')
else:
    print(f'반장은 {max_counts} 득표한 {max_name}입니다')
