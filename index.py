'''
print("Hello world")
commenting
jdsdas
ajsdnasdlasdasd
jdabsdasldasd
amdnas
'''

# print('Are you intrested? 1. yes 2. no')
# print("it's")

# Python variables
# name = 'Dami'
# age = 20
# account_balance = 299.99
# print(type(account_balance))

"""
# rules guiding variable declaration

1. Avoid using python keywords as a variable name
2. Variable names contains only alphabets, numbers and underscore.
3. I can only start an alphabets or number
4. It is case sensitive
5. It must be descriptive

"""
accountBalanceOfTheUser = 10 # camel case
account_balance_of_the_user = 10 # snake case
AccountBalanceOfTheUser = 10 # Pascal case

# Types of variable declaration
# 1. single variable and single value
name = 'Damilare'
# 2. single variable and multiple values
names = 'Dami', 'Jubril', 'Adeolu'
# print(names)
# 3. multiple variable single value
x = y = z = 10

# z = z + 10
# print(z)

# 4. Multiple variable and multiple value
x,y,z = 10, 20, 30
# print(z)

# if y == 10:
#     print('yes')
    
# concatenation

user = 30
message = 'Welcome back ' + str(user)
# print(message)

# print(user + 20)

# name, age, school, course, account_balance
# name = input('Name: ')
# age = input('Age: ')
# school = input('School: ')
# course = input('Course: ')
# expression = 'My name is ' + name + ' I am ' + age  + 'years old I am a student of ' + school + " studying " + course
# print(expression)

# print('Welcome', age)
# expression = 'My name is ' , name , ' I am ' , age , 'years old I am a student of ' , school , " studying " , course


# f-string
# print(f"welcome {name}")

# expression = f"My name is {name}. I am {age}years old, I am a student of {school} studying {course}."
# print(expression)

# dynamic variable
# name = input('Your name: ')

# print(f'Welcome  back {name}')


# Python datatypes
# 1.  Text type; str()
# 2. Number types;
    # i. integers int() e.g 23, 543
    # ii. float float() e.g 23.44
    # iii. complex complex() e.g 23 + 4j
# 3. sequence types;
    # i. List - list() e.g ['jerry', 'adeolu', 'mrs', 'akin', 'jubril', 'femi']
    # ii. Tuple - tuple() e.g ('jerry', 'adeolu', 'mrs', 'akin')
    # iii. range 
# 4. Boolean types; bool() e.g True  False
# 5. Set type; set() e.g {'jerry', 'adeolu', 'mrs', 'akin'}
# 6. mapping type; dict()
# 7. None type e.g None 
# 8. Binary types;
    # 1. byte 
    # ii. bytearray
    # iii. memoryview
    
val = 2 + 3j
# print(type(val))

students = ['jerry', 'adeolu', 'mrs', 'akin', 'jubril', 'femi']
# students
# print(type(students))

num = tuple(range(0, 10, 3))

# isMarried = bool(1)
# print(isMarried)

names = {'jerry', 'adeolu', 'mrs', 'akin'}
# nums = {2, 1, 4, 6, 2, 3, 5}
# print(nums)

student = {
    'name': 'Ade ojo',
    'age': 20,
    'course': 'Datascience'
}

# print(student['name'])
val = None
# print(type(val))

val = b'cat'
# print(type(val))

# python operators
# 1. arithmetic operator; +, -, *, /, **, // (floor division), % (modulus)
# 2. assignment operator; =, +=, -=, *=, /=, **=, //=, %=
# 3. comparison operator; ==, !=, >, <, >=, <=
# 4. logical operator; and, or, not
# 5. Identical operator; is, is not
# 6. Membership operator; in, not in,
# 7. bitwise operator;
#   & -> and
#   | -> or
#   ~ -> not
#   ^ -> xor




# print(5 % 2)
x = 10
x -= 2
# print(x)
# print(x != 8)


rice = True
beans = False
# print(rice or beans)
# print(not beans )

# conditional statement
x = 8

# if x == 5:
#     print('Yes')
    
# elif x == 3:
#     print('X is actually 8 not 5')

# else:
#     print('no')

rice = False
beans = True

# if rice and beans:
#     print('I am bringing rice and beans')

# elif beans:
#     print("there's beans but no rice.")

# else:
#     print('No food')

# age = int(input('Your age: '))

# if age >= 18:
#     print('Ticket issued successfully')
# else:
#     print('Too young for the movie')
    
# an applications the tells if a number is even or odd

# number = int(input("Number: "))
# if number % 2 == 0:
#     print('Even')    
# else:
#     print('Odd')

x = 5
y = 7

# print(x is 5)

students = ['Ayo', 'Ade', 'Ola']
# print('ola' not in students)

# print(bin(12))
# print(bin(5))
# print(bin(12 ^ 5))
# print(bin(~5))


#  Python strings

var = ' Hello World ' # ['H', 'e', 'l', 'l', 'o', ' ', ... ]
# print(len(var))
# print(var[3])
# print(var[-1])

# print(var[4:8])
# print(var[5:])
# print(var[:5])

# print(ord(' '))
# print(chr(104))

# print((bytes(104)))

# print(bin(ord('H')))

# functions/methods of type str

# print(var.upper())
# print(var.lower())
# print(var.capitalize())
# print(var.title())

# user = input('yes or no: ')
# if user.lower() == 'yes':
#     print('Ye ye..', user)
# else:
#     print('bye..')
    
# Assignment 
# Build a simple cbt app.


# print('Welcome to my cbt app')
# score = 0
# print('1. What is the opposite of Man a.) Manner b.) Woman') 
# user = input('Ans: ').strip()
# if user.lower() == 'b':
#     print('Gbayi..')
#     score += 1
# else:
#     print('Olodo')
    
    
# print(f'Your total is {score}')

var = '  *&Hello World//'
# # print(len(var))
# print(var)
# print(var.strip())
# print(var.strip('*&// '))

# words = 'hello everyone. I am glad to have you all around. welcome to python class.'

# # print(len(words.split()))
# print(words.split('.', 1))


# word counter app
# essay = input('Essay: ').strip()
# num_of_words =len(essay.split())
# print(f"Total words: {num_of_words}")

splitted = ['I', 'am', 'happy']

# print(" ".join(splitted))


# name = input('Name: ').strip().title()
# s_name = name.split()
# print(s_name)
# jn_name = ""
# for x in s_name:
#     jn_name += x[0]

# print(f"Your innitials are: {jn_name}")    

# loop
# 1. for loop
# 2. while loop

# for i in splitted:
#     print(i)

# students = ['Akin', 'Mrs', 'Jubril']
# for student in students:
#     print(f"{student} take your money")

# Palidrome checker
# name = input('Word: ').strip()

# if name.lower() == name[::-1].lower():
#     print(f'{name} is a palindrome')
# else:
#     print(f'{name} is not a palindrome')

# name = "damilare"
# print(name[::-1])


# sentence = input('Word: ').strip().split()
# vowels = 'aeiou'
# print(sentence)

# no_vowels = 0
# no_consonant = 0

# for i in sentence:
#     if i[0].lower() in vowels:
#         no_vowels += 1
#     else:
#         no_consonant +=1
        
        
# print(f'No. Vowels = {no_vowels} and No. Consonant = {no_consonant}')

string = 'Hello everyone. Hello ...'
# print(string.startswith('Hello'))
# print(string.endswith('everyone'))

# print(string.find('e', 7, 9))

# email validation
# email = input('Email: ').strip()

# if email.find('@') != -1 and email.find('.') != -1:
#     print('valid')
# else:
#     print('invalid')
    
f_name = 'Damilare'
l_name = 'Arise'

# print('{} {}'.format(f_name, l_name))

# print('My name is {} {}'.format(f_name, l_name))

# print(f'my name is {f_name} {l_name}')

# print(f_name.isalnum())


# special characters
exp = r'hello \nworld {1} {0}'.format(l_name, f_name)
# print(exp)

# '\n' -> nextline
# '\t' -> tab
# '\r' -> return
# '\b' -> backspace
# '\' -> escape


# user = input('ussd: ')
# ussd = '*312#'
# if user == ussd:
#     print("""
#         1. Data plan
#         2. Check balance
#     """)
#     choice = input('choice: ')
#     if choice == '1':
#         print('1. daily plan \n2.monthly plan')
#     elif choice == '2':
#         pass


# Python Collections/array
# 1. List; ordered, mutable/changeable, indexed, allows duplicate
fruits = ['apple', 'orange', 'mango', 'Orange', 'cherry']
# print(len(fruits))
# print(fruits[0:4])
# print(fruits[::-1])

# fruits[0] = 'pineapple'
# fruits.append('banana')
# fruits.insert(0, 'banana')
# fruits.extend(['banana', 'pawpaw'])

# fruits.pop(2)
# fruits.remove('apple')
# fruits.clear()

# print(fruits.index('orange'))
# fruits.reverse()
# fruits.sort(key=str.upper)
# fruits.sort(reverse=True)
# print(fruits)

num = [6, 3, 9 , 7, 0, 1 ]
# num.sort()
# print(num)

# print('Welcome to todoApp')
# database = []
# while True:
#     print('''
#         1. add todo
#         2. view todos
#         3. delete todo
#         4. edit todo
#         #. Exit
#     ''')
#     choice = input('choice: ').strip()
#     if choice == '1':
#         todo = input('Todo: ').strip().capitalize()
#         database.append(todo)
#         print('Todo add successfully')
        
#     elif choice == '2':
#         for x, item in enumerate(database, 1):
#             print(f"{x}. {item}")
    
#     elif choice == '3':
#         no = int(input('Delete Item no: '))
#         if no > len(database):
#             print('Number out of range')
#             continue
        
#         database.pop(no-1)
#         print('Todo deleted successfully')
    
#     elif choice == '4':
#         no = int(input('Edit Item no: '))
#         if no > len(database):
#             print('Number out of range')
#             continue
        
#         new = input('new todo: ').strip().capitalize()
#         database[no-1] = new
#         print('Todo edited successfully')


#     elif choice == '#':
#         print('Bye!')
#         exit()
        
#     else:
#         print('Invalid input')


#  enumerate class
# x =1
# for fr in fruits:
#     print(f"{x}. {fr}")
#     x+=1

# for x, fr in enumerate(fruits, 1):
#      print(f"{x}. {fr}")

# [
#     (1, 'apple'),
#     (2, 'orange'),
#     (3, 'mango'),
#     (4, 'Orange'),
#     (5, 'cherry')
# ]

# items = ['bag ', 'shoe', 'shirts']
# prices = ['2000', '3000', '2500']
# ratings = [3.5, 4.0, 2.5]

# for item, price, rating in zip(items, prices, ratings):
#     print(item, price, rating)

# While loop
# x = 10
# while x > 0:
#     print(x)
    
#     x -= 1

# x = 0
# while x < 10:
#     print(x)
#     x += 1

# balance = 100

# while balance >= 3.5:
#     print('''
#         1. Bread - $10
#         2. Milo - $3.5
#         3. Tv - $80
#         4. Speaker - $30
#     ''')
#     user = input('Purchase Item at no: ')
#     if user == '1':
#         balance -= 10
#     elif user == '2':
#         balance -= 3.5
#     elif user == '3':
#         balance -= 80
#     elif user == '4':
#         balance -= 30
        
# else:
#     print(f'Insufficient fund. Your balance is {balance}')


# continue and break

# ticket = 10
# while ticket > 0:
#     if ticket == 3:
#         print('Thank you.')
#         break
    
    
#     age = int(input('Age: '))
    
#     if age < 18:
#         print('Too young. go home my friend. ')
#         continue
    
    
#     ticket -= 1
#     print('Have your ticket,  remaining', ticket)


# while True:
#     user = input('Press enter to continue or 1 to stop: ')
#     if user == '1':
#         break

# print('I dey here')



# 2. Tuple; indexed, allows duplicate, immutable/unchangeable, ordered
fruits = ('mango', 'cherry', 'banana', 'mango')

# print(type(fruits))
# print(fruits[0:3])
# print(fruits[::-1])

# fruits[0] = 'apple'
# unpacking 
# a, b, c, d = fruits
# a1, *a, b = fruits
# print(b)

# print(fruits.index('mango'))
# print(fruits.count('mango'))

database = [
    ('1. What is my name', 'Dami')
]
# for ques, ans in database:
#     print(ques)


# 3. Set; undordered, immutable, unidexed, doesn't allow duplicate
fruits = {'mango', 'cherry', 'banana', 'mango'}
# print(len(fruits))
# print(list(fruits))
# *a, = fruits
# print(a)

# val1 = {5, 6, 1, 2}
# for i, val in zip(val1, fruits):
#     print(i, val)
# print(val1)

# fruits.add('apple')
# fruits.update(['apple', 'pineapple'])
# fruits.remove('Cherry')
# fruits.discard('Cherry')
# fruits.pop()
fruits.clear()
# print(fruits)

# database = ('dami',)
# print(type(database))

setA = {1, 2, 3, 4, 5, 6, 7}
setB = {1, 2, 8, 9}
setC = {1, 2, 3, 4}

# print(setA.union(setB))
# print(setA.intersection(setB))
# print(setA.difference(setB))
# print(setA.symmetric_difference(setB))

# setA.intersection_update(setB)

# print(setA.issuperset(setC))
# print(setC.issubset(setA))
# print(setA.isdisjoint(setB))
# print(setA)


# 4. Dictionary

car = {
    'brand': 'Toyota',
    'model': 'Lexus RX 350',
    'year': 2020,
    'isNew': True,
    'color': 'ash',
    # 'owner': {
    #     'fullname': 'akin',
    #     'gender': 'male',
    #     'ismarried': True,
    #     'location': {
    #         'street': 'ogooluwa',
    #         'city': 'osogbo'
    #     }
    # }
}

# print(car['brand'])

# car['year'] = 2025
# car['owner']['location']['city'] = 'Itaore'

# print(car['owner']['location']['city'])

# print(car.get('owner', 'Not Found'))

# car.update({'licensed': True, 'extras': ['tyre', 'fire extinguisher']})

# print(car['extras'][0])

# print(car.keys())

# for i, val in car.items():
#     print(i, val)



"""
1. collect the number of students taking the test
2. Register each students
3. call them out one after the other to take the test
4. show the student with the max score and min score
5. show the avarage score
"""

# questions_answers = [
#     ('1. What is the capital of Lagos state a.)Borno b.)Ikeja', 'b'), 
#     ('2. What is the capital of Japan a.) Accra b.) Tokyo', 'b')
# ]

# Q_A = {
#     '1. What is the capital of Lagos state a.)Borno b.)Ikeja': 'b',
#     '2. What is the capital of Japan a.) Accra b.) Tokyo': 'b'
# }
# for ques, ans in Q_A.items():
#     print(ques)
    
Q_A = [
    {
        'ques': "What is the capital of Lagos state a.)Borno b.)Ikeja",
        "ans": 'b',
        'mark': 5,
        "class": 'ss1'
    },
    {
        'ques': "What is the capital of Japan a.) Accra b.) Tokyo",
        "ans": 'b',
        'mark': 10,
        'class': 'ss2'
    }
]

# score = 0
# user_class = input('class: ') 
# for item in Q_A:
#     if item['class'] == user_class:
#         print(item['ques'])
#         user_ans = input('answer: ')
#         if user_ans == item['ans']:
#             score += item['mark']
    

# no_students = int(input("No. of students: "))
# students = []


# for x in range(no_students):
#     student = {
#         'name': input(f'Name {x+1}: '),
#         'class': input(f"Class (ss1 or ss2): "),
#         'score': 0
#     }
#     students.append(student)

# # print(students)  
  
# for student in students:
#     print(f"{student['name']} take your test")
    
#     for item in Q_A:
#         if item['class'] == student['class']:
#             print(item['ques'])
#             user = input('answer: ').strip().lower()
#             if user == item['ans']:
#                 student['score'] += item['mark']

        
# #     scores.append(score)
    
# print(students)
# print(scores)


# scores = [2, 4, 6]
# names = ['ade', 'ola', 'femi']
# # print(max(scores))
# ind_max = scores.index(max(scores))
# print(names[ind_max])

# sum(scores)/len(scores)


# Python function


# 1. Declaration stage
# 2.  Definition stage
# 3. Invokation stage



def greet():
    print('Hello')
    
    
def greetMe(name):
    print(f'Hello {name}')
    
# greet()

# user = input('Name: ')
# greetMe('Ojo')
    


def add(val1, val2):
    print('\nAddition func')
    # val1 = float(input('Value 1: '))
    # val2 = float(input('Value 2: '))
    res = val1 + val2
    print(f'Result: {res}')
    home()
 
def sub(val1, val2):
    print('\nSubtraction func')
    # val1 = float(input('Value 1: '))
    # val2 = float(input('Value 2: '))
    res = val1 - val2
    print(f'Result: {res}')
    home()


def home():
    print('\nMy calculator\n')
    val1 = float(input('Value 1: '))
    val2 = float(input('Value 2: '))
    print('''
        1. add
        2. sub
        #. exit
    ''')
    user = input('operation: ')
    if user == '1':
        add(val1, val2)
    elif user == '2':
        sub(val1, val2)
    elif user == '#':
        exit()
    else:
        print('Invalid input')
        home() # recursive function
          
# home()



def greet(name, dept = 'DSE', level=1):
    
    print(f'Hello {name}. welcome to {dept} department.')
    
    
# greet('Dami', 'Analysis')





# Global variables and local variable 

val = 10 # global variable

def add5():
    global val2, val
    
    val2 = 5 # local variable
    
    val = val + 10
    print(val + val2)
    

def sub5():
    print(val)
    
# add5()
# sub5()


bal = 0

def dashboard():
    print(f"""
    Welcome back....
    Balance = {bal}   

    1. Deposit
    2. Withdraw
    #. Exit
    """)
    choice = input('choice: ')
    if choice == '1':
        deposit()
    
    elif choice == '2':
        withdraw()
        
    elif choice == '#':
        exit()
        
def deposit():
    global bal
    
    amount = float(input('Amount: '))
    if amount < 1:
        print('Invalid amount')
        deposit()
        
    bal += amount
    print(f'${amount} deposited successfully. Balance is ${bal}\n')
    dashboard()
    
def withdraw():
    global bal
    
    amount = float(input('Amount: '))
    if amount < 1:
        print('Invalid amount')
        withdraw()
        
    bal -= amount
    print(f'${amount} withdrawn successfully. Balance is ${bal}\n')
    dashboard()

# dashboard()


db = []

def addTodo():
    
    todo = input('Todo: ')
    db.append(todo)
    print('Todo added')
    
def viewTodo():
    print(db)
    db.pop(1)
    
# addTodo()   
# viewTodo()



# def hello():
#     return 'Helloo'
    
# print(hello())


def add5(val:float|int|None = 0) -> float | int:
    """
    it adds 5 to the given value
    """
    return val + 5

def mul5(val):
    return val * 5

def evaluate(val):
    res = add5(val) + mul5(val)
    print('Result =', res)
    
# evaluate(2)

import json, os

def getDatabase():
    if os.path.exists('database.json'):
        file = open('database.json', 'r')
        database = json.loads(file.read())
    else:
        file = open('database.json', 'w')
        database = []
        file.write(json.dumps(database))
        
    return database

def save(db):
    file = open('database.json', 'w')
    file.write(json.dumps(db))
    

def home():
    print('''
        Welcome to SQI Bank
    
    1. Register
    2. Log in
    #. Exit   

    ''')

    choice = input('choice: ')
    if choice == '1':
        register()
    elif choice == '2':
        login()
    elif choice == '#':
        exit()
    else:
        home()
        
def register():
    print('Register\n')
    user = {
        'name': input('Fullname: '),
        'email': input('email: '),
        'password': input('Password: '),
        'balance': 0.0
    }
    db = getDatabase()
    db.append(user)
    save(db)
    print('registration successful')
    login()

def login():
    print('Login\n')
    email = input('email: ')
    password = input('Password: ')
    db = getDatabase()
    for user in db:
        if user['email'] == email and user['password'] == password:
            print('Login successfully')
            dashboard(user)
        else:
            continue
            
    print('Invalid email or password')
    home()
 

def dashboard(user:dict):
    
    print(f'''
        Welcome back, {user['name']}
        Account balance: ${user['balance']}  
        
        1. Deposit
        2. Withdraw
        3. Check balance
        4. Transfer
        5. Change password
        #. Back home
        
    ''')
    choice = input('choice: ')
    if choice == '1':
        deposit(user)
    elif choice == '2':
        withdraw(user)
    elif choice == '3':
        checkbalance(user)
    elif choice == '#':
        home()
    else:
        print('Invalid input')
        dashboard(user)
        

def deposit(user):
    amount = float(input('Amount: '))
    if amount < 1:
        print('Invalid Amount')
        
    else:
        user['balance'] += amount
        updateDB(user)      
        print(f'${amount} deposited successful')
    
    dashboard(user)
    
def updateDB(user):
    db = getDatabase()
    for i, each in enumerate(db):
        if each['email'] == user['email']:
            db[i] = user
            # db[i].update({'balance': user['balance']})
            # db[i]['balance'] = user['balance']
            
            
            
    save(db)

def withdraw(user):
    amount = float(input('Amount: '))
    if amount < 1:
        print('Invalid Amount')
    elif amount > user['balance']:
        print('Insufficient fund')
        
    else:
        user['balance'] -= amount
        updateDB(user)
        print(f'${amount} deposited successful')

def checkbalance(user):
    print(f'Your account balance is {user['balance']}')
    dashboard(user)

 
# home()

# import json


# database =['Ayo', 'Ade']
# # print(database[0])
# str_db = json.dumps(database)
# # print(str_db[0])

# file = open('database.json', "r")
# # file.write(str_db)
# database = json.loads(file.read())
# print(database)


db = ['Ayo', 'ade']
# file = open('file.json', 'w')
# file.write(json.dumps(db))

# file = open('file.json', 'r')
# db = json.loads(file.read())
# print(db[0])


# from oop import CarConfig

# mycar = CarConfig()
# print(type(mycar))
