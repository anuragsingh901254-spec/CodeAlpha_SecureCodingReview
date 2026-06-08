username = input("Username: ")
password = input("Password: ")

stored_username = "admin"
stored_password = "Strong@123"

if username == stored_username and password == stored_password:
    print("Login Successful")
else:
    print("Invalid Credentials")