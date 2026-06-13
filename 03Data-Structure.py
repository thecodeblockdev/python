# List

my_list = [ "Charger", 23, False, True, 68.7, ["Badminton", "Programming"] ]
# print(my_list[2])

# A list is mutable

my_list[4] = 78.7
# print(my_list)
my_list[5][0] = "Swimming"
# print(my_list)
my_list.append("Television")
# print(my_list)

# print(len(my_list))

# todo = ["Record Python Tutorials", "Edit", "Upload"]
# print(todo)
# todo.append("Review")
# print(todo)
# todo[3] = "Check Analytics"
# print(todo)


empty_list = []

# Append
empty_list.append("Finish DS Part")
empty_list.append(23)
empty_list.append(False)
empty_list.append(["List", "Sets"])
# print(empty_list)

# empty_list.insert(2, "Learning Python")

# print(empty_list)

# empty_list.pop()
# empty_list.pop()
# empty_list.pop()
# empty_list.pop()

# print(empty_list)

data = ["banana", "banana", "apple", "banana", "cherry", "banana"]
# data.remove("banana")
# print(data)

num = [1, 3, 9, 90, -89, 34]
# num.sort()

# print(num)

letters = ["a", "z", "d", "e", "f", "k"]
# letters.sort()
# print(letters)

list_data = [1, 2, 3, 4, 56, 7, 8,80 ]
# print(list_data[::-1]) trick to reverse a list using slicing
list_data.reverse()
# print(list_data)

my_data = [1, 2, 3, 4, 5, 6, 6, 6, 6, 6, 7, 8, 8, 8, 8, 9, 9, 9, 9, 10]
# print(my_data.count(9))

# Real-world use cases of a Python LIST
shopping_cart = ["Laptop", "Mouse", "Headphones"]
shopping_cart.append("Phone Case")
# print(shopping_cart)

temperatures = [22.4, 23.4, 45.6, 54.7, 48.9]
average_temp = sum(temperatures) / len(temperatures)
# print(average_temp)

grades = [87, 90, 76, 88]
highest = max(grades)
lowest = min(grades)
# print(f"Top: {highest}, Bottom: {lowest}")

# username in a web app

users = ["ankit1234", "mary45", "dataQueen"]

# if "ankit12345" in users:
    # print("Welcome back Ankit")


# List Slicing

fruits = ["apple", "banana", "cherry", "mango", "orange"]
# print(fruits[1:4])  # ['banana', 'cherry', 'mango']
#
# print(fruits[:3])

# [start:stop:step]
# print(fruits[0:6:2])
#
# print(fruits[::-1])


# Tuple

dob = ("Ankit", 25, "15th August 1999", 28.5, 28.5, False, ("Badminton", "Programming"))
# print(dob)

# print(dob[-1])

# print(dob[-1][1])

# dob[1] = 26
# dob.append("Tuples")

# Slicing

# print(dob[1:6])
# print(dob)

# Error IndexError Tuple out of Range
# print(dob[10])


coordinates = (28.61, 77.20)
menu_for_monday = ("Juice", "Rajma Chawal", "Chole Bhature")


# ✅ Supports:

# Indexing
#
# Slicing
#
# Nested values
#
# Duplicate values

# ❌ Does NOT support:
#
# Append
#
# Remove
#
# Reassign items

# Dictionary

# "apple" => "A fruit"
# "book" => "A collection of Pages"

# my_dict = {
#     "my_name": "Ankit",
#     "age": 25,
#     "country": "India"
#     # "age": 30
# }
# print(my_dict)

# print(my_dict["roll"])

# print(my_dict.get("roll"))

# my_dict["age"] = 28
# print(my_dict)

# my_dict["roll"] = 22
#
#
# my_dict.pop("age")
# print(my_dict)

# Python Set

my_numbers_set = { 1, 2, 2, 3, 3, 4, 4, 5, 6 }
print(my_numbers_set)

my_numbers_set.add(10)

print(my_numbers_set)

my_new_set = set([10, 20, 20, 30, 30, 40])
print(my_new_set)

a = {1, 2, 3}
b = {3, 4, 5}

my_combined_set = a | b
print(my_combined_set)

# intersections
print(a & b)

# Difference
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a - b)  # Output: {1, 2}
print(b - a)

# Symmetric difference

a = {1, 2, 3}
b = {3, 4, 5}

print(a ^ b)

student_A = {"Python", "SQL", "Excel"}
student_B = {"Excel", "Power BI", "JavaScript"}

print(student_A ^ student_B)

