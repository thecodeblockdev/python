# functions
from itertools import count
from pyexpat.errors import messages


# 🤖 (AwesomeRobo)

# Boil water
# Add tea leaves
# Add sugar
# Add milk
# Pour into cup
# Serve ☕


# def make_tea(sugar):
#     print("Boil water")
#     print("Add tea leaves")
#     if True:
#         print("Add sugar")
#     print("Add milk")
#     print("Pour into cup")
#     print("Serve ☕")
#     print("====")
#
# make_tea(True) # with sugar
# make_tea(False) # Without Sugar

def call_my_name(name, age):
    print(f"My name is {name}")
    print(f"My age is {age}")
# call_my_name("Ricky", 26)


# call_my_name("Megha", 23)
# call_my_name("Akansha", 21)


# Default Arguments

def making_sandwich(fillings="ketchup"):
    print(f"Sandwich prepared with {fillings}")
# making_sandwich("Jam")

def send_email(user, message = "Welcome to our platform"):
    print(f"sending email to {user}")
    print(f"Message: {message}")
# send_email("Ankit", )

# send_email("Ricky", "Thanks for signing up for the Python Course")


# Keyword Arguments
# Positional Arguments

# “Vanilla, cone, sprinkles!”
# “Flavor = Vanilla, Type = Cone, Topping = Sprinkles”
#
# def order_ice_cream(flavor, type, topping):
#     print(f"You ordered a {type} with {flavor} and {topping}.")
#
# order_ice_cream("Chocholate", "Cone", "Cherry")
#
# # Keyword Arguments
# order_ice_cream(topping = "nuts", flavor="Chocolate", type="cup")
# # Positional Arguments
# order_ice_cream("nuts", "chocolate", "cup")
#

# Arbitrary Keyword Arguments
#           *args, **kwargs

#
# def lunchbox(*snacks):
#     print("ALl of your snacks")
#     for all_snacks in snacks:
#         print(f"- {all_snacks}")

# lunchbox("Sandwich", "Pizza", "Ice-cream", "Alu Paratha")

# {
#     "drinks": "frooti",
#     "dessert" : "Cake",
#     "Spoon" : "Yes"
# }

# def lunchbox2(**snacks):
    # print("Your all data")
    # for k, v in snacks.items():
    #     print(f"- {k}:{v}")


# lunchbox2(drinks = "cola", dessert = "cake", icecream = "yes")




# Understanding RETURN vs PRINT

# 🧁 Meet the Chef and the Waiter
# Imagine a chef in a kitchen making a cake.
# And a waiter serving the cake to the customer.
#
# The chef is like a function.
#
# The cake is like the result/output.
#
# The waiter is how the result gets back to the table.

# def say_hello():
#     print("Hiiii!")
# say_hello()
#
# message = say_hello()
# print("Message is", message)



# def get_cake():
#     return "Your cake is ready"
#
# waiter = get_cake()
#
# print(waiter)
#
# def add(a, b):
#     return a + b
#
# result = add(5, 10)
# print(result)

# Quick Example of Save It, Multiply It
# and Send It to Another Function

# def greet():
#     return "Hello, Ankit!"
#
# message = greet()  # saving the returned value
# print(message)     # Output: Hello, Ankit!
#
# def get_salary():
#     return 5000
#
# bonus = get_salary() * 2  # multiply the returned value
# print("Bonus Pay:", bonus)  # Output: Bonus Pay: 10000
#
#
# def get_name():
#     return "Ankit"
#
# def welcome(user):
#     return f"Welcome, {user}!"
#
# message = welcome(get_name())  # using returned value as input
# print(message)  # Output: Welcome, Ankit!


# Function within a function (A very simple example)


# def outer_fn():
#     print("Hii from the outer fn")
#     def inner_fn():
#         print("Hii from inner fn")
#     inner_fn()
#     print("Hii from the outer fn")
# outer_fn()


# Anonymous function


# 5 * 3 = 15

# def price_cal(x, y):
#     return x * y

# price = lambda x, y: x * y

# value = price(5, 3)
# print(value)

# Imagine you just need to cut a fruit (a simple task):

# Regular function: You grab your big knife (a well-defined function).
#
# Lambda function: You grab your small, simple knife (a lambda) for a quick cut.

# cut_fruits = lambda fruit: fruit.upper()
# print(cut_fruits("apple"))

# def upper_fruit(fruit):
#     return fruit.upper()
#
# print(upper_fruit("Apple"))

# Scope

# Python has 4 levels of scope, and we remember them using the LEGB rule:
# Local → Enclosing → Global → Built-in

# Local
#
# def say_hello():
#     name = "Ankit"
#     print(name)

# say_hello()

# Enclosing

# def outer():
    # job = "Software Engineer"
    # print(x)
    # def inner():
    #     x = 10
        # print(job)
        # print(x)
    # inner()
# outer()

# Papa
# kids
# kids
# Papa

# Parents => kids
# Kids => Kids



# def parent():
    # chocolate = True
    # print(kids_choco)

    # def kids():
    #     kids_choco = "Vanilla"
    #     print(chocolate)
    # kids()
# parent()


# Global Scope
# mango_tree = "Mango"

# def house1():
#     print(mango_tree)
# house1()

# def house2():
    # print(mango_tree)

    # def kitchen():
    #     print("From Inside of the kitchen", mango_tree)
    # kitchen()

# house2()

# Built-in Scope

# print(len("Ankit"))


# Global

count = 0

def update():
    global count
    count += 10
    print(count)

update()
print(count)

# nonlocal – Changing a Variable in the Outer Function

def outerfn():
    x = 20
    def innerfn():
        nonlocal x
        x += 20
        print(x)
    innerfn()
    # print(x)
outerfn()

print("===========")


import math_logic

print(math_logic.num)





































