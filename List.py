i=[1,7,12.5,"UNCODEMY",True]
print(i[2])
b=len(i)
print(b)

if (b==0):
    print("List is empty")
else:
    print("list is not empty")

    ####################################

    # sum and avg of all no.
num=[1,2,4,5]
sum(num)
print(sum(num))
print(max(num))
print(min(num))

#cal prod of all elements
prod=1
for value in num:
    prod*=value
    print("The product of all elements ",prod)

#Count even and odd numbers
val=[1,2,4,5,9]
even_number=0
odd_number=0
for num in val:
    if num%2==0:
        even_number=even_number+1
    else:
        odd_number=odd_number+1
print("Count for even numbers is ", even_number)
print("Count for even numbers is ", odd_number)


    