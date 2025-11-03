# class -> blueprint/template of an object
#  self - a reference to the class

class CarConfig:
    __brand = None
    model = None
    
    def __init__(self, brand, model):
        self.__brand  = brand
        self.model = model
        # print('hello')
        self.__dashboard()
    
    def __dashboard(self):
        print('''
            1. start
            2. reverse
            3. drive
            4. stop
            #. exit
        ''')
        choice = input('Choice: ')
        if choice == '1':
            self.start()
        
        elif choice == '2':
            self.reverse()
        elif choice == '3':
            self.drive()
        elif choice == '4':
            self.stop()
        elif choice == '#':
            exit()
        else:
            print('error..')
            self.__dashboard()
    
    def start(self):
        # self.__brand = 'Toyota'
        print(f'Car {self.__brand} has started')
        self.__dashboard()
    
    def reverse(self, speed:float=10):
        print(f"The {self.__brand} is reversing at {speed}km/hr")
        self.__dashboard()
        
    def drive(self, speed:float=10):
        print(f"The {self.__brand} is driving at {speed}km/hr")
        self.__dashboard()
    
    def stop(self):
        print(f'The {self.__brand} has stopped')
        self.__dashboard()

# outside the class

# mycar = CarConfig('Toyota', 'Venza')
# mycar.__brand = 'Mercedes'
# mycar.__dashboard()
# print(mycar.__brand)

# print(type(mycar))
# mycar.__brand = 'Toyota'
# print(mycar.__brand)

# mycar.start()
# mycar.reverse(10)



# jubrilcar = CarConfig()
# print(jubrilcar.__brand)


# Component of OOP
# 1, Encapsulation
# 2, Inheritance

name = 'Akin'
name = 'jubril'
print()

class Parent:
    __surname = 'Ojo'
    firstname = None
    
    def __init__(self, fname):
        self.firstname = fname
        
    
    def intro(self):
        return f'My name is {self.__surname} {self.firstname}'
        
    def getSurname(self):
        return self.__surname
        
# par = Parent()
# par.intro()


class Child(Parent):
    hobby = 'code'

    def __init__(self, fname):
        super().__init__(fname)
        # Parent.__init__(self, fname)
    
    def intro(self):
        print(f"{super().intro()}. I love to {self.hobby}")
        
        
        # print(f'My name is {self.getSurname()} {self.firstname}. i love to {self.hobby}')
    
# chi = Child('Jubril')
# chi.intro()

# Modularization

# scripts
# Module
# Library
# Framework


# import json, os, time, datetime, calendar, random, pyttsx3
# from datetime import datetime as dt
# print('Loading..')
# time.sleep(2)
# print('done')

# print(dt.now())
# print(calendar.calendar(2025))
# print(random.randint(1000000000, 1099999999))

li = ['Apple', 'Banana', 'Orange']
# print(random.sample(li, 2))
# print(random.choice(li))

# engine = pyttsx3.init()
# voices = engine.getProperty('voices') 
# engine.setProperty('voice', voices[1].id)
# engine.say('Transaction successfull')
# engine.runAndWait()

# from config import todo_config
# todo_config.hello()


# from config.todo_config import hello
# from bank import BankConfig

# hello()
# sqi_bank = BankConfig('SQI')
# sqi_bank.home()

# class SQIBank(BankConfig):
#     pass


from config.todo_config import TodoConfig

class TodoApp(TodoConfig):
    name = None
    
    def __init__(self, app_name, database):
        self.name = app_name
        super().__init__(database)
        
        
    def home(self):
        print(f'''
            Welcome to {self.name} App 
             
            1. Add todo
            2. View todo
            3. Delete todo
            #. Exit 
        ''')
        
        choice = input('Choice: ')
        if choice == '1':
            self.addTodo()
        
    def addTodo(self):
        todo = input('Todo: ')
        message = self.perform_addTodo(todo)
        print(message)
        self.home()
        
# mytodo = TodoApp('SQI Todo', [])
# mytodo.home()


import requests

res = requests.delete('https://fakestoreapi.com/products/1/')

print(res)