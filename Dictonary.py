
#Exercise 1: Basic Dictionary Operations
my_dict ={"Name":"Sonali", "Gender":"Female"}
print(my_dict)
#To add a new key
my_dict['City'] = "Bengaluru"
#val1=["Age"]= "30"
print (my_dict)
#To modify an existing key
my_dict['City'] = 'Bangalore'
print(my_dict)
#To access a value
print(my_dict["Name"])
print(my_dict.get('Name'))
# to remove a key
print("The given dictionary:",my_dict)
remove_value= my_dict.pop("Gender")
print("Removed value from dictonary: ",remove_value)
print("Updated dictonary",my_dict)
# del dict["key"]
student ={'Name':'Peter','age':21,'program':'m.tech'}
print(student)
del student["program"]
print("Updated dictonary: ",student)
#Exercise 2: Dictionary Operations
#Use dict.items() to get all key-value pairs as a view of tuples
item_student= student.items()
print("view of tuples from dictnary:",item_student)
#Use the in operator — "key" in dict — to check key existence; it returns True or False
if 'age' in student:
    print("Key 'Age' exists in the dictionary.")
else:
    print("Key 'Age' does not exist in the dictionary.")

#Exercise 3: Dictionary from Two Lists # type: ignore
names = ["Riya", "Vimla", "Sonali"]
ages = [25, 30, 35]
age_dict = dict(zip(names, ages))
#age_dict = dict(zip(ages,names))
print(age_dict) 
#Exercise 4: Clear Dictionary # type: ignore
# Exercise 5: Merge Dictionaries
names = ["Riya", "Vimla", "Sonali"]
ages = [25, 30, 35]
#merged = {names| ages}
#print(merged)
# Exercise 6: Access Nested Dictionary
# Exercise 7: Access ‘history’ Key From a Nested Dictionary
# Exercise 8: Initialize Dictionary with Default Values
# Exercise 9: Rename a Key of Dictionary
# Exercise 10: Delete a List of Keys