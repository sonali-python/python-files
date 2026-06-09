



student ={"Name":"Sonali", "Gender":"Female",'Age':30}
new = ['Name','Age']
for i in new:
    student.pop(i)
print(student)

def square (num):
    return num*num
print(square(4))

def greet(name):
    return "Hello"+name
print(greet('Alice'))

def calc (x,y):
    print(add(x+y))
    print()