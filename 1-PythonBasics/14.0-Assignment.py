
users= { 1 : {"username" : "Niranjanp", "password" : "Test@123"},
     2 : {"username" : "Ramu", "password":"Test@987" }
     }
usersLength = len(users)
print(f"No of users : {usersLength}")

def login():
    uname= input("Enter the username: ")
    pwd= input("Enter the Password: ")
    for details in users.values():
        if( details["username"] == uname  and details["password"] == pwd):
            print("Welcome!! ", uname )
            return
        
    print("Login Failed!!")
    signup = input("Do you want to Sign up(yes/no) : ").lower()
    if(signup == "yes"):
        signupUserName = input("Enter the username :")
        signupPassword = input("Enter the password :")
        id = len(users) +1

        users[id] = {"username" : signupUserName , "password" : signupPassword }
        print(f"After user added : {users}")
        return
    elif(signup == "no"):
        print("Thanks for Visting us")

login()

