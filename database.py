import mysql.connector as sql

conn = sql.connect(
    host = '127.0.0.1',
    port = '3306',
    user = 'root',
    password = 'password',
    database = 'september_db'
)
conn.autocommit = True
mycursor = conn.cursor()

# DDL - Data Definition Language -: e.g CREATE, ALTER, DROP

# query = 'DROP TABLE user_table'
# query = 'DROP DATABASE september_db'
# query = 'CREATE DATABASE september_db'

# query = '''CREATE TABLE user_table(
#     id INT AUTO_INCREMENT PRIMARY KEY,
#     fullname VARCHAR(50),
#     email VARCHAR(50) UNIQUE,
#     password VARCHAR(50),
#     account_no VARCHAR(10) UNIQUE,
#     account_bal FLOAT(10,2),
#     date_created DATETIME DEFAULT CURRENT_TIMESTAMP
#     )'''

# query = 'ALTER TABLE user_table DROP account_bal'
# query = 'ALTER TABLE user_table ADD account_bal FLOAT(10, 2) AFTER account_no'
# query = 'ALTER TABLE user_table CHANGE COLUMN balance balance FLOAT(10, 2) DEFAULT 0.0'

# mycursor.execute(query)


# DML - Data manipulation language -: e.g INSERT, UPDATE, DELETE

# query = 'INSERT INTO user_table(fullname, email, password, account_no) VALUES(%s, %s, %s, %s)'
# values = ('Dami Dami', 'dami@gmail.com', '1234', '1234567890')
# mycursor.execute(query, values)


from checkpw import confirmPass
from random import randint

def create_account():
    print('Sign up\n')
    
    fullname = input('Fullname: ')
    email = input('Email: ')
    password = confirmPass()
    while password == None:
        password = confirmPass()
    
    account_no = randint(2000000000, 2099999999)
        
    values = (fullname, email, password, account_no)
    query = 'INSERT INTO user_table(fullname, email, password, account_no) VALUES(%s, %s, %s, %s)'
    mycursor.execute(query, values)
    
    print('Registration successfull')

# create_account()

# query = 'UPDATE user_table SET password = %s WHERE id= %s'
# values = ('1234', 2)
# mycursor.execute(query, values)

# query = 'DELETE FROM user_table WHERE id = 2'
# mycursor.execute(query)

# DQL - Data Query language -: e.g SELECT
# query = 'SELECT * FROM user_table'
# mycursor.execute(query)
# details = mycursor.fetchall()
# print(details)

# query = 'SELECT * FROM user_table WHERE email = %s AND password = %s'
# value = ('jb@gmail.com', '12345')
# mycursor.execute(query, value)
# details = mycursor.fetchone()
# print(details)