#
#
# students = []
# scores = {
#     # "Alice" : []
# }
#
# for i in range(1):
#     student_name = input(f"Enter name of student {i + 1} ")
#     students.append(student_name)
#
#     subject1 = int(input("Enter marks of subject 1: "))
#     subject2 = int(input("Enter marks of subject 2: "))
#     subject3 = int(input("Enter marks of subject 3: "))
#
#     scores[student_name] = [subject1, subject2, subject1]
#     # scores["Alice"] = [ 58, 56, 57 ]
#
# for each_student in students:
#     marks = scores[each_student]
#     average = sum(marks) / 3
#
#     print(f"Student name: {each_student}")
#     print(f"Marks: {marks}")
#     print(f"Average.2f {average}")
#
#     if average >= 40:
#         print("Pass")
#     else:
#         print("Fail")



#
# list_cities = ["Ahmedabad", "Patna", "Mumbai", "Delhi"]
#
# list_cities.sort()
#
# print(list_cities)


# cities = []
#
# for i in range(4):
#     city_name = input(f"Enter city number {i + 1}  ")
#     cities.append(city_name)
# print(cities)
#
# #
# unique_cities = set(cities)
# print(unique_cities)
# print("Number of uniques cities are", len(unique_cities))
#
# # Convert it back to a list
# sorted_alphabetically = list(unique_cities)
# sorted_alphabetically.sort()
# print(sorted_alphabetically)

# 100% correct



# fruits = ("apple", "banana", "orange", "grapes")
#
# user_fruit = input("Search for a fruit ").lower()
# # Apple => apple
#
# if user_fruit in fruits:
#     print("Available")
# else:
#     print("Not Available")



# "I am Ankit"
# I : 1
# am : 1
# Ankit : 1

# I am am Ankit

# I : 1
# am : 2
# Ankit : 1


# sentence = input("Enter a sentence ").lower()
#
# words = sentence.split()
#
# word_count = {}
#
# for word in words:
#     if word in word_count:
#         word_count[word] += 1
#     else:
#         word_count[word] = 1
#
# for word, count in word_count.items():
#     print(f"{word}: {count}")

# print(words)
# print(type(words))

# Get input from both users
user1_input = input("Enter 3 hobbies for Friend 1 (comma-separated): ").lower()
user2_input = input("Enter 3 hobbies for Friend 2 (comma-separated): ").lower()

# Convert input to sets
hobbies1 = set(user1_input.split(","))
hobbies2 = set(user2_input.split(","))

# Remove extra spaces
hobbies1 = {hobby.strip() for hobby in hobbies1}
hobbies2 = {hobby.strip() for hobby in hobbies2}

# Find common hobbies
common = hobbies1.intersection(hobbies2)

# Unique hobbies
unique_user1 = hobbies1.difference(hobbies2)
unique_user2 = hobbies2.difference(hobbies1)

# Print results
print("\n🤝 Common hobbies:", common)
print("🧍‍♂️ Unique to Friend 1:", unique_user1)
print("🧍‍♀️ Unique to Friend 2:", unique_user2)

























