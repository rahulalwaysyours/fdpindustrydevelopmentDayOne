class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age 

person1 = Person("Rahul Kesarwani", 30)
print(person1.name)  # Output: Rahul Kesarwani
print(person1.age)   # Output: 30

class PrivatePerson:
    def __init__(self, name, age):
        self.__name = name  # Private attribute
        self.__age = age    # Private attribute

    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age
    
    def __setattr__(self, name, value):
        if name in ['_PrivatePerson__name', '_PrivatePerson__age']:
            raise AttributeError(f"Cannot modify private attribute '{name}'")
        super().__setattr__(name, value)
    
private_person = PrivatePerson("Aditi Gupta", 28)
print(private_person.get_name())  # Output: Rahul Kesarwani
print(private_person.get_age())   # Output: 30

# Attempting to modify private attributes will raise an error
try:
    private_person.__name = "Vikram Singh"
except AttributeError as e:
    print(e)  # Output: Cannot modify private attribute '__name'
try:
    private_person.__age = 35
except AttributeError as e:
    print(e)  # Output: Cannot modify private attribute '__age'   

person2 = PrivatePerson
