#basic set operation
set1= {3,5,6}
set2= {6,7,8}
print("print the sets: ",set1,set2)
set1.add(7)
print("Addition of element in set1", set1)
set1.remove(3)
print("Remove of element in set1", set1)
print("**********")
# clear all elements 
set1= {3,5,6}
set2= {6,7,8}
print("print the sets: ",set1,set2)
set1.clear()
print (set1)

print("*************")

#length of set
set1 ={1,2,3,4,5,6}
print("print the set: ",set1)
print ("length of set ",len(set1))
print("**********")
# Check if a set is empty
set3={}
print("Set3 is empty ",set3)
set1 ={1,2,3,4,5,6}
print ("length of set ",len(set1))
print("print the set: ",set1)
set1.clear()
print (set1)
if len(set1) == 0:
    print("The set is empty",set1)
else:
    print("The set has values", set1)

print("**********")
set1={1,2,3,6}
set2={3,4,5,6,7}
union_set= set1 |set2
print("Union of sets: ", union_set)

intersection_set= set1 & set2
print ("Intersection of sets: ",intersection_set)

difference_set = set1 -set2
print("Differnece in sets:",difference_set)
print("**********")
# Symmentric Difference
set1={1,2,3,6}
set2={3,4,5,6,7}
set3= set1.symmetric_difference (set2)
print("symmentric difference of set=", set3)

print("**********")
#Max min of set
set1={10, 20, 30, 40}
print("max of set=",max(set1))
print ("max of set=",min(set1))
print("**********")
# sum of set of elemnets
set2={11, 12, 30, 40}
print ("Sum of set is: " ,sum(set1))

