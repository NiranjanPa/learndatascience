database = {"Name" : "Niranjan",
            "age"  : 23,
            "Sex"  : "Male"
           }
print("*********Print dictionary******************")

print(database)
#Can Access the dict values as below
print(database["age"])
print(database.get("Name"))

#Dictionary Methods
print(database.keys())
print(database.values())
print(dict(database.items()))
print("*********Loop 1 using keys***************************")
for key in database.keys():
    print(f" Key : {key} and Value : {database[key]}")
print("*********Loop 2 using items***************************")

for key, val in database.items():
    print(f"Key:{key} and Value:{val}")

print("*********Loop 3***************************")
users= { 1 : {"username" : "Niranjanp", "password" : "Test@123"},
     2 : {"username" : "Ramu", "password":"Test@987" }}

for details in users.values():
    print(details)
    print(details["username"])