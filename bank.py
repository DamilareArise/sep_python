
import json, os

class BankConfig:
    __bank_name = None
    
    def __init__(self, name):
        self.__bank_name = name
        # self.home()
    
    def getDatabase(self):
        if os.path.exists('database.json'):
            file = open('database.json', 'r')
            database = json.loads(file.read())
        else:
            file = open('database.json', 'w')
            database = []
            file.write(json.dumps(database))
            
        return database

    def save(self, db):
        file = open('database.json', 'w')
        file.write(json.dumps(db))
        

    def home(self):
        print(f'''
            Welcome to {self.__bank_name} Bank
        
        1. Register
        2. Log in
        #. Exit   

        ''')

        choice = input('choice: ')
        if choice == '1':
            self.register()
        elif choice == '2':
            self.login()
        elif choice == '#':
            exit()
        else:
            self.home()
            
    def register(self):
        print('Register\n')
        user = {
            'name': input('Fullname: '),
            'email': input('email: '),
            'password': input('Password: '),
            'balance': 0.0
        }
        db = self.getDatabase()
        db.append(user)
        self.save(db)
        print('registration successful')
        self.login()

    def login(self):
        print('Login\n')
        email = input('email: ')
        password = input('Password: ')
        db = self.getDatabase()
        for user in db:
            if user['email'] == email and user['password'] == password:
                print('Login successfully')
                self.dashboard(user)
            else:
                continue
                
        print('Invalid email or password')
        self.home()
    

    def dashboard(self, user:dict):
        
        print(f'''
            Welcome back, {user['name']}
            Account balance: ${user['balance']:,}  
            
            1. Deposit
            2. Withdraw
            3. Check balance
            4. Transfer
            5. Change password
            #. Back home
            
        ''')
        choice = input('choice: ')
        if choice == '1':
            self.deposit(user)
        elif choice == '2':
            self.withdraw(user)
        elif choice == '3':
            self.checkbalance(user)
        elif choice == '#':
            self.home()
        else:
            print('Invalid input')
            self.dashboard(user)
            

    def deposit(self, user):
        amount = float(input('Amount: '))
        if amount < 1:
            print('Invalid Amount')
            
        else:
            user['balance'] += amount
            self.__updateDB(user)      
            print(f'${amount} deposited successful')
        
        self.dashboard(user)
        
    def __updateDB(self, user):
        db = self.getDatabase()
        for i, each in enumerate(db):
            if each['email'] == user['email']:
                db[i] = user
                # db[i].update({'balance': user['balance']})
                # db[i]['balance'] = user['balance']
                
                
                
        self.save(db)

    def withdraw(self, user):
        amount = float(input('Amount: '))
        if amount < 1:
            print('Invalid Amount')
        elif amount > user['balance']:
            print('Insufficient fund')
            
        else:
            user['balance'] -= amount
            self.__updateDB(user)
            print(f'${amount} deposited successful')

    def checkbalance(self, user):
        print(f'Your account balance is {user['balance']:,}')
        self.dashboard(user)
        
        
# mybank = BankConfig('SQI')
# print(mybank.getDatabase())

# user = {'name': 'Arise Damilare', 'email': 'dami@gmail.com', 'password': '1234', 'balance': 0}

# mybank.__updateDB(user)


from config.bank_config import BankConfiguration as BK
from checkpw import confirmPass, pw


class MyBank(BK):
    
    __bank_name = None
    
    def __init__(self, name):
        self.__bank_name = name
        super().__init__()
        
        
    
    def home(self):
        print(f'''
            Welcome to {self.__bank_name} Bank
        
        1. Register
        2. Log in
        #. Exit   

        ''')

        choice = input('choice: ')
        if choice == '1':
            self.register()
        elif choice == '2':
            self.login()
        elif choice == '#':
            exit()
        else:
            self.home()
            
    
    def register(self):
        print('\nRegister\n')
        
        fullname = input('Fullname: ')
        email = input('Email: ')
        password = confirmPass()
        while password == None:
            password = confirmPass()
            
        response = self.registerUser(fullname, email, password)
        print(response['message'])
        
        if response['status']:
            self.login()
        else:
            self.home()
        
    def login(self):
        email = input('Email: ')
        password = pw.pwinput()
        response = self.loginUser(email, password)
        print(response['message'])
        
        if response['status']:
            user = response['user']
            self.dashboard(user)  
        else:
            self.home()
        
           
    def dashboard(self, user):
        id, fullname, email, password, account_no, balance, date = user
        print(f'''
            Welcome back, {fullname}
            Account balance: ${balance:,}  
            
            1. Deposit
            2. Withdraw
            3. Check balance
            4. Transfer
            5. Change password
            #. Back home
            
        ''')
        choice = input('choice: ')
        if choice == '1':
            self.deposit(id)
        elif choice == '2':
            self.withdraw(id)
        elif choice == '3':
            self.checkbalance(id)
        elif choice == '#':
            self.home()
        else:
            print('Invalid input')
            self.dashboard(user)
            
    
    def deposit(self, user_id):
        print('\nDeposit\n')
        try:
            amount = float(input("Amount: "))
        except Exception as e:
            print('Error:', e)
            self.deposit(user_id)
        else:  
            res = self.performDeposit(user_id, amount)
            message = res['message']
            print(message)
            user = res['user']

            self.dashboard(user)
            
       
            
mybank = MyBank('SQI')
mybank.home()