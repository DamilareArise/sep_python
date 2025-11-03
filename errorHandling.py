# 1. runtime error 
# 2. compile type error


# nums = range(10)
# print(nums[15])


# number  = int(input('Number: '))
# print(number)



# 1. try
# 2. except
# 3. finally 
# 4. else 

# name = 'Jerry'

# try:
#     print(name)
# except: 
#     print('Error occured... try again!')


try:
    number  = int(input('Number: '))
    # print(name)
# except ValueError as v:
#     print('error:', v)
    
# except NameError as n:
#     print('error:', n)
    
except Exception as e:
    print('error:', e)
    
else:
    print(number)
    
finally:
    print('Hello I am here')
    
    

