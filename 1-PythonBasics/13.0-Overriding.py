class A():
    def printUser(self):
        print("User name is")

class B(A):
    def printUser(self, name):
        print(f"user name is {name}")

b = B()
b.printUser("Niranjan")
a = A()
a.printUser("")