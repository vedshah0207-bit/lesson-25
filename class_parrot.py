# 1) Create a class named `Parrot`.
class parrot:

# 2) Define a class attribute `species = "bird"`.
#    (This attribute is shared by all objects of the class.)
    family = "bird"

# 3) Define the constructor method `__init__(self, name, age)`:
#    a) This method runs when a new object is created.
#    b) It takes two inputs: `name` and `age`.
#    c) Store these values using instance attributes:
#       - `self.name = name`
#       - `self.age = age`
    def __init__(self, name, age):
        self.name = name
        self.age = age

# 4) Create (instantiate) two objects of the `Parrot` class:
#    a) `blu = Parrot("Blu", 10)`
#    b) `woo = Parrot("Woo", 15)`
blu = parrot("Blu", 10)
woo = parrot("Woo", 15)

# 5) Access and print the class attribute `species` using both objects:
#    a) Print that Blu is a bird.
#    b) Print that Woo is also a bird.
print("Blu's family is {}".format(blu.family))
print("Woo's family is {}".format(woo.family))
print()

# 6) Access and print the instance attributes (`name` and `age`) for each object:
#    a) Print Blu’s name and age.
#    b) Print Woo’s name and age.
print("Blu's name is", blu.name, "\nBlu's age is", blu.age)
print()
print("Woo's name is", woo.name, "\nWoo's age is", woo.age)