class Encapsule:
    def __init__(self,name, password):
        self.name = name
        self.__password = password
    def printus(self):
        print(f"UserName {self.name} and {self.__password}")
        


class Test(Encapsule):
    def __init__(self, name, password):
        super().__init__(name, password)  ##Calling Parent Constructor


a= Test("Niranjan", "ihjkjk")
a.__password
a.printus()
        