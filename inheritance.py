text = "Hi Sonali how are you"
x= text[::-1]
print(x)

class A:
    ab = 23
    def m1(self):
        print("Uncodemy")
class B(A):
    b=44
obj= B()
print(obj.ab)
obj.m1()
print(obj.b)

#single inheritence
class A:
    a=10
class B(A):
    b=20
obj=B()
print(obj.a)

# Multilevel Inheritance
class A:
    a=10
class B(A):
    b=20
class C(B):
    c=30

obj=C()

print(obj.a)
print(obj.b)
print(obj.c)


# Multiple Inheritance
class A:
    a=10
class B:
    b=20
class C(A, B):
    c=30
obj=C()
print(obj.a)
print(obj.b)

#hirarchical Inheritance
class A:
    a=10
class B(A):
    b=20
class C(A):
    c=30
obj1=B()
obj2=C()
print(obj1.a)
print(obj2.a)

#hybrid inheritance
class A:
    a=10
class B(A):
    b=20
class C(A):
    c=30
class D(B,C):
    d=40
obj=D()
print(obj.a)
print(obj.b)
print(obj.c)
print(obj.d)