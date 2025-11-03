from random import randint
import mysql.connector as sql

class BankConfiguration:
    
    __mycursor = None
    __conn =None
    
    def __init__(self):
        self.__conn = sql.connect(
            host = '127.0.0.1',
            port = '3306',
            user = 'root',
            password = 'password',
            database = 'september_db'
        )
        self.__conn.autocommit = True
        self.__mycursor = self.__conn.cursor()
    
    def registerUser(self, fullname, email, password):
        
        if not fullname or not email or not password:
            return {
                'status': False,
                'message': 'Fill all input fields'
            }
        
        account_no = randint(2000000000, 2099999999) 
        query = 'INSERT INTO user_table(fullname, email, password, account_no) VALUES(%s, %s, %s, %s)'
        values = (fullname, email, password, account_no)
        
        self.__mycursor.execute(query, values)
        return {
                'status': True,
                'message': 'Registration successful'
            }
    
    def loginUser(self, email, password):
        if  not email or not password:
            return {
                'status': False,
                'message': 'Fill all input fields'
            }
        
        query = 'SELECT * FROM user_table WHERE email=%s AND password=%s'
        values = (email, password)
        self.__mycursor.execute(query, values)
        user = self.__mycursor.fetchone()
        if user:
            return {
                    'status': True,
                    'message': 'login successful',
                    'user': user
                }
            
        else:
            return {
                    'status': False,
                    'message': 'Invalid email or password'
                }
            
        
    def getUser(self, user_info):
        query = "SELECT * FROM user_table WHERE id = %s or account_no=%s"
        value = (user_info, user_info)
        self.__mycursor.execute(query, value)
        user = self.__mycursor.fetchone()
        return user
    
    def updateBalance(self, user_id, balance):
        query = "UPDATE user_table SET balance=%s WHERE id=%s"
        values = (balance, user_id)
        self.__mycursor.execute(query, values)
        
        user = self.getUser(user_id)
    
        return user
    
    def performDeposit(self, user_id, amount):
        user = self.getUser(user_id)
        balance = user[5]
        
        if amount < 1:
            return {
                'status': False,
                'message': 'Invalid Amount',
                'user': user
            }
            
        balance += amount
        user = self.updateBalance(user_id, balance)
        return {
            'status': True,
            'message': f'${amount:,} Deposited successfully. Your balance is ${balance:,}',
            'user': user
        }
        
         