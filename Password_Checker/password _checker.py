print("="*27)
print("Welcome to Password Checker")
print("="*27)

# Original password
orig_password = "hello@123456"   # Original password

attempt = 0
max_attempts = 3
for password in range(3):
    password = input("Enter your password : ")
    attempt += 1
    
    if password == orig_password:
        print("Access Granted !")
        break
    elif password == "":

        print("Password cannot be empty!","you have",(max_attempts-attempt),"attempts left")
    elif password != orig_password: 
        print("Wrong password ! you have",(max_attempts-attempt),"attempts left")
else:
        print("Account Locked! Too many incorrect attempts.")