from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def speak(self):
        pass
class Dog(Animal):
    def speak(self):
        print("Woof")
dog= Dog()
dog.speak()

# Polymorpism
class cat:
    def speak(self):
        print("Meow")
class dog:
    def speak(self):
        print("Woof")
animals= [cat(),dog()]
for animal in animals:
    animal.speak()


    ##############
    a= "Hi Good Evening"
words = a.split()
print (words)

test= a[::-1]
result= " ".join(reversed(words))
print (result)

print (test)