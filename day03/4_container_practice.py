# 실습
# 국어 시험 85점
# 영어 시험 90점
# 수학 시험 78점

# 1)

dict = {'국어' : 85,
        '영어' : 90,
        '수학' : 87}

print(dict)

# 2)
dict['파이썬'] = 100
print(dict)

# 3) 
for k, v in dict.items():
    print(f'{k}는 {v}입니다')

# 수강생 명단

python_class = {"철수","영희","민수"}
data_class = {"영희","지현","민수"}

# 1)
print(python_class & data_class)

# 2)
print(python_class - data_class)

# 3)
print(python_class | data_class)