a = 1
while a<=5:
    print(a,end=" ")
    a+=1


## Attemt login 3 times

Attempt =1
while Attempt <=3:
    print (f"login attempt {Attempt}")
    Attempt +=1

## nested loop- usename and password is right
users = ["admin", "test"]
passwords = ["1234", "wrong"]
for user in users:
    for password in passwords:
        if user == "admin" and password == "1234":
            print (f"Test Passed:{user},{password}")
        else:
            print (f"Test Failed:{user},{password}")

        #print (f" For user {user},password is {password}")
