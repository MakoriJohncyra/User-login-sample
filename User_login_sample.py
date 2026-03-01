print('Create account now!')
username = input('Enter your username: ')
password = input('Enter your password: ')

print('Account created successfully!') 
print('Login to your account!')

input_username = input('Enter your username: ')
input_password = input('Enter your password: ')

if input_username == username and input_password == password:
    print('Login successful!')
else:
    print('Login failed! Please check your username and password.')