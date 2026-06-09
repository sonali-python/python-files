# Basic Tuple Operation
my_tuple = (3,5,6,"Hello",11.5,True)
print(my_tuple)

print("******************")

#Create tuple of 3 cities Print all using loop
cities= ("mumbai","delhi","chennai","kolkota")
for city in cities:
    print(city)

#If "admin" exists → print "Valid"
my_tuple= ("admin", "guest", "test")
if "admin" in my_tuple:
    print("valid")

# my_tuple= ("admin", "guest", "test")
# my_tuple[0]= "test1" # gives error

valid_status = (200, 201)
response_code = 200
if response_code in valid_status:
    print("API Passed")