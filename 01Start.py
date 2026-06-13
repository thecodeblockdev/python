from idlelib.colorizer import prog_group_name_to_tag

# Variables

# Chess.com

playername = "John Wick"
level = "beginner"
color = "Black"
move = "e4"
move = "e5"
move = "e6"
# print(playername, level, color, move)

# Declaring a python Variable (Naming Conventions)

# 1stUser =

player_name = "Captain Jack Sparrow"

# Case-Sensitive
# Name = "John"
# name = "Jack"
# print(Name, name)

# python reserved keywords not allowed as variable names
number_one = 20

# print(print)


# Updating the values

battery = 100
# print(battery)
battery = 75 # After using Phone for 20 minutes
# print(battery)

# Data Types

#  Car => SUV, Sedan, Hatchback, ev, copue

# Int = 2, 3, 4, 5, 10, 100
# 5 + 5
# Floats = 13.4, 56.9
# Booleans = True and False
# String = "Here is my intro"
# Advance Data Type
# List
# Dictionary

user_name = "Ankit"
subscribers = 50
area_of_interes = ["AI", "Cinema", "Sports"]
is_verified = True
views = 1200.9


name = "Jack"
temp = 34.6
is_verified = False


# x = 10.9
# print(type(x))

# c c++
# int x = 10
#
# String data = ""
#
# const x = 20

# Data Types Explained

# Number Data Types

# int
# float
# complex

# Integer

x = 1
y = 723615763257
z = -65246

# print(type(x))
# print(type(y))
# print(type(z))

# Floats

a = 4.99
b = -3.44
c = -9877623576372.0

r = -87.7e100

# print(type(a))
# print(type(b))
# print(type(c))
# print(r)

# complex

p = 2+5j
q = 2j
s = -5j

# print(type(p))
# print(type(q))
# print(type(s))


# Strings

''
""
my_name = "My name is Ankit"
# print(my_name)


# Let's learn Python
my_data = "Let's learn Python"
my_data_2 = 'Let"s learn Python'

# print(my_data, my_data_2)
# print('It"s all right buddy you too can learn Python')

#

my_para = ''' 

To,
    The Bank Manager (SBI)
    subject :  Please accept my approval

'''
# print(my_para)

# Strings are Arrays 😄

# Index based with 0

# 0      1    2     3      4
# ["Ankit", 23, 23.87, True, False]

#  0 First person
#  1 Second person
#  2 Third person
#  3 Fourth person

# main.py
# main.py




# my_name = "kshgefjsadcjsahdgcsj"
# extracted_data = my_name[19]
# print(len(my_name))
# print(extracted_data)

# String Slicing

# data_set = "Hey My Name is Ankit"

# Extract Ankit
# print(data_set[0:3])
# print(len(data_set))
# #
# extracting_ankit = data_set[15: 20]
# print(extracting_ankit)
# print(data_set)

data_set = "Hey My Name is Ankit"
# Slicing from Start
# print(data_set[3])
# print(data_set[:6])
# Slicing from end
# print(data_set[3:])

# Slicing from backwards(-negative slicing)


few_numbers = "QWERTY"

# print(few_numbers[-5:-3])



# Define a list
my_list = [10, 20, 30, 40, 50, 60]

# # Negative slicing to get elements from the end
# print(my_list[-3:])    # Output: [40, 50, 60] (last 3 elements)
# print(my_list[-5:-2])  # Output: [20, 30, 40] (from index -5 to -2)
# print(my_list[-1])     # Output: 60 (last element)

# String example
text = "Hello, World!"
# print(text[-6:-1])     # Output: "World" (characters from index -6 to -1)

# Writing good programs

# Concatenating String
# Adding or Joining

data_1 = "Hello"
data_2 = "Ankit"

num1 = 5
num2 = "3"

# print(data_1 + " " +data_2)
# print(num1 + num2)

# formatting string

"My name is Ankit and my age is 23"

age = 23
name = "Ankit"
# Wrong way results into an error(Typerror)
# print("My name is " + name + "And my age is " + age)
# F string

# print(f"My name is {name} and I am {age} year's old")

# Python Boolean

# have_ticket = False
# saw_the_movie = True

# print(10>7) # True
# print(23 == "23")


# Operators


# Arithmetic operators

# Operands are on which operators performs some operations / operates on
# print(10 + 23)
# print(10 - 23)
# print(10 * 23)
# print(10 / 23)
# print(10 % 23)
# print(5 % 4)
# print(2  ** 10) #2*2*2*2*2
# print(20 // 3) # 6
# Assignment operators

x = 5
x = x + 3
x += 3 # x = x+3
x -= 2
# print(x)
x *= 4 # x = x * 4
# print(x)
x /= 4 # x = x / 4
# x //= 4 # x = x / 4
# print(x)
x %= 2 #Remainder # x = x % 2
# print(x)

x **= 3 # 1*1*1 # x = x**3
# print(x)

# Comparison operators

# print( 3 == 4)
# print(10 != 8) # is 10 not equals to 8 #True
# print(10 > 5) # True
# print(9 < 4) #False
#
# print(10 >= 10) #True
# print(5 <= 7) #True

# Logical operators

# and
# or
# not

x = 30
# print(x >= 30 and x < 20) #Expression that evaluates to a certain value #Boolean
     # TRUE       FALSE


# print(x >= 60 or x < 20)
        # False     False

# Not
a = 100
# print(not(a < 80 and a >= 120)) #True #False






# Identity operators

# IS
memory_data = "010101010"
memory_data2 = "01010101"

# print(memory_data is memory_data2)

# IS not

# print(memory_data is not memory_data2)


# Membership operators

# In
# Not in

fruits = ["Banana", "Cherry", "Mango"]
# print("Mango" in fruits) # Is Mango availabe in Fruits List ?

# print("Banana" not in fruits) # Is Pineapple not availabe in Fruits List ?


# Bitwise operators

# Operator Precedence
# BODMAS
# PEMDAS

result = (10 + 20) * 2  # 60
result_2 = 10 + (20 * 2)  # 50
# print(result, result_2)


# print(3 * 2 **3) # 24

age = 25
# print(age > 18 and age < 30)  # True (comparisons happen first)



# Python Input

# input
# I want you to develop a program that accepts user_name and then prints it
# Aks user their age and add +5 to it and mention in 5 year's you wil be
# age+5 years old

# user_name = input("What is your name?")
# print(f"Your name is {user_name}")
# print(type(user_name))

# Type Conversion
# user_age = int(input("Enter your age?"))
# print(f"In 5 years you will be {user_age + 5} years old")

# is_student = input("Are you a student of this University").lower() == "yes"
# print(f"Student status: {is_student}") # True


# Control Flow (easy-peasy)

# Minimum age to enter a bar in India is at least 18

# user_age = int(input("What is your age "))
#
# if user_age >= 18:
#     print(f"You are allowed to enter the bar because u are {user_age} years old")
# else:
#     print(f"You are not allowed as you are just {user_age} years old")
#     print(f"Please wait {18 - user_age} years more to become legal")

# Write a program to provide grade for different marks

# enter_marks = int(input("Enter your marks "))
# if enter_marks >= 80:
#     print("You are in Grade A")
# elif enter_marks >= 60:
#     print("You are in Grade B")
# elif enter_marks >= 30:
#     print("You Successfully Passed the test but work hard")
# else:
#     print("You seriously need to work hard")

# Javascript example for if-else
# let age = 20
# if(age >= 20){
#     console.log(`You are ${age} years old and allowed to enter the bar`)
# }
# else-if
#



# Temperature
# temp = 19
#
# if temp > 50:
#     print("Climate change is real")
# elif temp >40:
#     print("It's getting real hott")
# elif temp > 20:
#     print("Quite chilly but average sunny")
# else:
#     print("Is this winter")

# Loops

# WET = Write Everything Twice
# DRY = Do not repeat yourself
# Print "Ankit" 5 times

# print("Ankit")
# print("Ankit")
# print("Ankit")
# print("Ankit")
# print("Ankit")

# Task: print your name 5 Times
# using both loops

# While
# For

# 1.) While loop => Until something is True

# 1 to 5

i = 1
while i < 10:
    # print(i)
    i += 1

# Analogy Table / How it is evaluated

# curr boolean output updated value
# 1      True      1       2
# 2      True      2       3
# 3      True      3       4
# 4      True      4       5
# 6      True      6       7
# 7      True      7       8
# 8      True      8       9
# 9      True      9       10
# 10     False

# Ankit 5 times

count = 1
while count <= 5:
    # print(f"{count} Ankit")
    count += 1

# While-break

# while True:
#     print("I am being printed like forever")
#     break

# print("=========")

i = 1
while i < 6:
    # print(i)
    if i == 3:
        break
    i += 1

# While-continue

# 0 to 10 but not the number 5
# print("======")

i = 0
while i < 10:
    i += 1
    if i == 5:
        continue
    if i == 7:
        continue
    # print(i)



# i = 1
# while i <= 10:
#     print(i)
#     i += 1
# else:
    #  print("I is no longer less than 10")



# For Loop

for x in "01234565":
    print(x)

# Range function
# range(0, 10)


# 0
# 1
# 2
# 10
print("===")

# for num in range(1, 101):
#     print(num)





























