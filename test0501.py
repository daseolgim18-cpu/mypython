a = 4
print(a)

a = 123
print(a)

a = -178
print(a)

a = 0
print(a)

a = 1.2
print(a)

a = -3.45
print(a)

a = 4.24E10
print(a)

a = 4.24e-10
print(a)

a = 0o177
print(a)

a = 0x8ff
b = 0xABC
print(b)

a = 3
b = 4
print(a + b)
print(a - b)
print(a * b)
print(a / b)

a = 3
b = 4
print(a ** b)

print(7 % 3)
print(3 % 7)

print(7 // 4)

print("Hello World")

print("Python is fun")

print("""Life is too shortt, You need python""")

print('''Life is too shortt, You need python''')

food = "Python's favorite food is perl"
print(food)

say = '"Python is very easy." he says.'
print(say)

food = "Python\'s favorite food is perl"
print(food)

say = '\"Python is very easy.\" he says.'
print(say)

multiline = "Life is too short\nYou need python"
print(multiline)

multiline = """
            Life is too short
            You need python
            """
print(multiline)

head = "Python"
tail = " is fun!"
print(head+tail)

a = "python"
print(a * 2)

a = "Life is too short"
print(len(a))

a =  "Life is too short, You need Python"
print(a[0])
print(a[12])
print(a[-1])
print(a[0:4])

a = "20230331Rainy"
date = a[:8]
weather = a[8:]
print(date)
print(weather)

print("I eat %d apples." %3)

number = 3
print("I eat %d apples." %number)

print("I eat %s apples." %"five")

num = 10
day = "three"
print("I ate %d apples. so I was sick for %s days." %(num, day))

print("rate is %s" %3.234)

print("My success is %d%%." %100) 

print("%10s"%"hi")

print("%-10sjane"%"hi")

print("%0.4f"%3.42134234)

print("%10.4f"%3.42132141)

name = '홍길동'
age = 30
print(f'나의 이름은 {name}이고 나이는 {age}입니다')
print(f'나는 내년이면 {age + 1}살이 됩니다.')

print(f'{"hi":<10}')
print(f'{"hi":>10}')
print(f'{"hi":^10}')

print(f'{{ and }}')

print(f'{"hi":=^10}')
print(f'{"hi":=<10}')

y = 3.4134324
print(f'{y:0.4f}')
print(f'{y:10.4f}')

a = "hobby"
print(a.count('b'))

print(",".join('abcd'))

a = "Python is the best choice"
print(a.find('b'))
print(a.find('k'))

a = "hi"
print(a.upper())

a = " hi "
print(a.lstrip())

a = "HI"
print(a.lower())

a = " hi "
print(a.rstrip())

a = " hi "
print(a.strip())

a = "Life is too short"
print(a.replace("Life", "Your leg"))

a = "Life is too short"
print(a.split())

b = "a:b:c:d"
print(b.split(':'))

a = [1, 2, 3]
print(a)
print(a[0])
print(a[2])
print(a[-1])
print(a[0] + a[2])

a = [1, 2, 3, ['a', 'b', 'c']]
print(a[0])
print(a[-1])
print(a[3])
print(a[-1][0])

a = [1, 2, 3, 4, 5]
print(a[0:2])

b = a[:2]
c = a[2:]
print(b)
print(c)

a = [1, 2, 3]
b = [4, 5, 6]
print(a+b)

print(a*3)
print(len(a))

a = [1, 2, 3]
a[2] = 4
print(a)

a = [1, 2, 3]
del a[1]
print(a)

a = [1, 2, 3, 4, 5]
del a[2:]
print(a)

a = [1, 2, 3]
a.append(4)
print(a)
a.append([4,5])
print(a)

a = [1, 4, 3, 2]
a.sort()
print(a)

a = ['a', 'd', 'c', 'b']
a.sort()
print(a)

a = ['a', 'd', 'c', 'b']
a.reverse()
print(a)

a = [1, 2, 3]
a.insert(0, 4)
print(a)
a.insert(3, 5)
print(a)

a = [1, 2, 3, 1, 2, 3]
a.remove(3)
print(a)

a = [1, 2, 3]
print(a.pop())
print(a)

a = [1, 2, 3, 1]
print(a.count(1))

a = [1, 2, 3]
a.extend([4, 5])
print(a)

b = [6, 7]
a.extend(b)
print(a)

t1 = (1, 2, 'a', 'b')
print(t1[1])
print(t1[3])
print(t1[1:])
print(t1[:2])

t1 = (1, 2, 'a', 'b')
t2 = (3, 4)
t3 = t1 + t2
t4 = t2 * 3
print(t3)
print(t4)
print(len(t1))

dic = {'name': 'pey', 'phone': '010-9999-1234', 'birth': '1118'}
print(dic)

a = {1: 'a'}
a[2] = 'b'
print(a)
a['name'] = 'pey'
print(a)
a[3] = [1, 2, 3]
print(a)

del a[1]
print(a)

grade = {'pey': 10, 'jullet': 99}
print(grade['pey'])
print(grade['jullet'])

a = {1:'a', 2:'b'}
print(a[1])
print(a[2])

dic = {'name': 'pey', 'phone': '010-9999-1234', 'birth': '1118'}
print(dic.keys())
print(list(dic.keys()))
print(dic.values())
print(dic.items())

a = {1:'a', 2:'b'}
a.clear()
print(a)

dic = {'name': 'pey', 'phone': '010-9999-1234', 'birth': '1118'}
print('name' in dic)
print('email' in a)
print(dic.get('name'))
print(dic.get('phone'))
print(dic.get('nokey'))
print(dic.get('nokey', 'foo'))

s1 = set([1, 2, 3])
print(s1)

li = list(s1)
print(li)
print(li[0])

t1 = tuple(s1)
print(t1)
print(t1[0])

s2 = set("Hello")
print(s2)

s1 = set([1, 2, 3, 4, 5, 6])
s2 = set([4, 5, 6, 7, 8, 9])
print(s1 & s2)
print(s1.intersection(s2))
print(s1 | s2)
print(s1.union(s2))
print(s1-s2)
print(s2-s1)
print(s1.difference(s2))
print(s2.difference(s1))

s1 = set([1, 2, 3])
s1.add(4)
print(s1)

s2 = set([1, 2, 3])
s2.update([4, 5, 6])
print(s2)

s3 = set([1, 2, 3])
s3.remove(2)
print(s3)

a = True
b = False
print(type(a))
print(type(b))

print(1 == 1)
print(2 > 1)
print(2 < 1)

print(bool('python'))
print(bool(''))
print(bool([1, 2, 3]))
print(bool([]))
print(bool(0))
print(bool(3))

a = [1, 2, 3]
print(id(a))
b = a
print(id(b))
print(b)
print(a is b)
a[1] = 4
print(a)
print(b)

a = [1, 2, 3]
b = a[:]
print(b)
a[1] = 4
print(a is b)
print(a)
print(b)

a, b = ('python', 'life')
print(a)
print(b)

(a, b) = 'python', 'life'
print(a)
print(b)

[a, b] = ['python', 'life']
print(a)
print(b)

a = b = 'python'
print(a)
print(b)

a = 3
b = 5
a, b = b, a
print(a)
print(b)

money = True
if money:
    print("택시를 타고 가라")
else:
    print("걸어가라")

x = 3 
y = 2
print(x > y)
print(x < y)
print(x == y)
print(x != y)

money = 2000
if money >= 3000:
    print("택시를 타고 가라")
else:
    print("걸어가라")

money = 2000
card = True
if money >=3000 or card:
    print("택시를 타고 가라")
else:
    print("걸어가라")

print(1 in [1, 2, 3])
print(1 not in [1, 2, 3])
print('a' in ['a', 'b', 'c'])
print('j' not in 'python')

pocket = ['paper', 'cellphone']
card = True
if 'money' in pocket:
    print("택시를 타고 가라")
else:
    if card:
        print("택시를 타고 가라")
    else:
        print("걸어가라")

pocket = ['paper', 'cellphone']
card = True
if 'money' in pocket:
    print("택시를 타고 가라")
elif card:
    print("택시를 타고 가라")
else:
    print("걸어가라")

score = 80
if score >= 60:
    message = "sucess"
    print(f'{message}')
else:
    message = "failure"
    print(f'{message}')

treeHit = 0
while treeHit < 10:
    treeHit = treeHit + 1
    print("나무를 %d번 찍었습니다." %treeHit)
    if treeHit == 10:
        print("나무 넘어갑니다.")


#prompt = '''
#1. Add
#2. Del
#3. List
#4. Quit        

#Enter number:
#'''

#while number != 4:
#    print(prompt)
#    number = int(input())


coffee = 10
money = 300
while money:
    print("돈을 받았으니 커피를 줍니다.")
    coffee = coffee - 1
    print("남은 커피의 양은 %d개입니다" %coffee)
    if coffee == 0:
        print("커피가 다 떨어졌습니다. 판매를 중지합니다.")
        break

a = 0
while a < 10:
    a = a + 1
    if a % 2 == 0:
        continue
    print(a)

test_list = ['one', 'two', 'three']
for i in test_list:
    print(i)

a = [(1,2), (3,4), (5,6)]
for (first, last) in a:
    print(first + last)

marks = [90, 25, 67, 45, 80]

number = 0
for mark in marks:
    number = number + 1
    if mark >= 60:
        print("%d번 학생은 합격입니다."%number)
    else:
        print("%d번 학생은 불합격입니다."%number)

marks = [90, 25, 67, 45, 80]

number = 0
for mark in marks:
    number = number + 1
    if mark < 60:
        continue
    else:
        print("%d번 학생은 합격입니다."%number)

add = 0
for i in range(1, 11):
    add = add + i
print(add)

# for문을 활용한 구구단 출력 - 1
"""for i in range(1, 10):
    print("")
    print(f'{i}단 구구단 출력')
    for j in range(1, 10):
        print(f'{i} * {j} = {i*j}')
"""

# for문을 활용한 구구단 출력 - 2
"""
num = int(input("출력하고 싶은 구구단은? "))
print(f'{num}단 구구단 출력')
for i in range(1, 10):
    print(f'{num} * {i} = {num*i}')
"""

# while문을 활용한 구구단 출력 - 1
"""
i = 0
while i < 9:
    i = i + 1
    print("")
    print(f'{i}단 구구단 출력')
    j = 0
    while j < 9:
        j = j + 1
        print(f'{i} * {j} = {i*j}')
"""

# while문을 활용한 구구단 출력 - 2

i = 0
num = int(input("원하는 숫자를 입력해주세요: "))
print("")
print(f'{num}단 구구단 출력')
while i < 9:
    i = i + 1
    print(f'{num} * {i} = {num*i}')


def add(a,b):
    return a+b

a = 3
b = 4
c = add(a,b)
print(c)

def add(a,b):
    result = a + b
    return result

c = add(4, 5)
print(c)

def say():
    return 'Hi'

a = say()
print(a)

def sub(a, b):
    result = a - b
    return result

a = sub(20, 10)
print(a)

def add_many(*args):
    result = 0
    for i in args:
        result = result + i
    return result

result = add_many(1, 2, 3)
print(result)

result = add_many(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print(result)

def add_mul(choice, *args):
    if choice == "add":
        result = 0
        for i in args:
            result = result + i
    elif choice == "mul":
        result = 1
        for i in args:
            result = result * i
    return result

result = add_mul('add', 1, 2, 3, 4, 5)
print(result)

result = add_mul('mul', 1, 2, 3, 4, 5)
print(result)

def say_myself(name, age, man=True):
    print("나의 이름은 %s입니다." %name)
    print("나이는 %d입니다." %age)
    if man:
        print("남자입니다.")
    else:
        print("여자입니다.")

result = say_myself(name = '홍길동', man=True, age =30)
"""result = say_myself('홍길동', 30, man=True)"""
print(result)

#a = input()
#print(a)

#number = input("숫자를 입력하세요: ")
#print(number)

print("life"+"is"+"too short")
print("life","is","too short")

for i in range(10):
    print(i, end = " ")
