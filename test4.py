class A:
    a=22 # parameter self self@A
    def m(self):
        print ("Uncodemy")
        print(A.a)
obj= A()
print(obj.a)
obj.m()
#############################

def check_even_odd(num):
    if num % 2 ==0:
        print (f"Number {num} is even:")
    else:
        print(f"Number {num} is odd:",{num})
check_even_odd(6)

class A:
    a=10
class B(A):
    b=20
obj=B()
print(obj.a)