class Employee:
    def __init__(self, name, senior_status):
        self.name = name
        self.senior_status = senior_status
        print(f"Employee name {name} and status: {senior_status}")
        


class Manager(Employee):
    def __init__(self, name, senior_status, teamSize):
        super().__init__(name, senior_status)
        self.teamSize = teamSize
    
    def show(self):
        print(f"Manages {self.teamSize} people")

a = Manager("Niranjan", "Senior", "90")
print(a.show())
