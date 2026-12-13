username = 'Mary'
password = 'swordfish'
user = input('enter you username: ')

if user == username:
    print('Hello, Mary')
    pw = input('enter your password: ')
    if pw == password:
        print('Access granted.')
    else:
        print('Wrong password.')
else:
    print('wrong email')


            
