#Create a login system using logical operators:
#Username must be "admin"
#Password must be "1234"
#Display login success or failure

username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin" and password == "1234":
    print("Login Successful")
else:
    print("Login Failed")