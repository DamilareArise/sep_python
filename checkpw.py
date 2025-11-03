import pwinput as pw

def confirmPass():
    password = pw.pwinput()
    confirm = pw.pwinput(prompt='Confirm Password: ')
    if password != confirm:
        print('Password does not match')
        return None
        
    return password