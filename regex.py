import re

def validateEmail(email):
    pattern = r'^\w+@\w+\.\w+$'
    matche = re.match(pattern, email)
    if matche:
        print('Valid')
    else:
        print('Invalid')
    
    
# email = input('Email: ')
# validateEmail(email)


text = 'I have 234 cars, 500 houses and 123 jets'
pattern = r'\d{3}'
# new = re.sub(pattern, 'some', text)
# print(new)

# search = re.search(pattern,text)
search = re.findall(pattern,text)
# print(search)