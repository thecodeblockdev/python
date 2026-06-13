
# File Handling

# Save data (like notes, scores, logs)
# Read data (like user settings or stored information)
# Keep records that remain even after the program ends
# That's where file handling comes in


# 🧠 In Developer Terms:
# File handling allows:

# Reading logs/configurations
# Saving user input
# Writing reports or exports
# Managing data in .txt, .csv, .json, etc.

# open() = opening your notebook ("data.txt")
# read() = reading what's written
# write() = writing new stuff
# close() = putting the notebook away


# file_handling = open("filename", "mode")

file_handling = open("data.txt", "r")
# print(file_handling.read())

new_file = open("newdata.txt", "w")
new_file.write("I am again updated")
new_file.close()
# print(new_file.read())

# New Variable

access_data = open("newdata.txt", "r")

# print(access_data.read())

new_data_file = open("notes.txt", "a")
new_data_file.write("Buy Fruits \n")
new_data_file.write("Shoot Python Handling Video")

# new_data_file.close()

# Accessing Data
access_data_new = open("notes.txt", "r")
# print(access_data_new.readline())

# print(access_data_new.readlines())
# print(access_data_new.read())

# "r" => read
# "w" => Write new data to file old data is deleted
# "a" => Append

# Correct way to do file handling

with open("sample.txt", "w") as file:
    file.write("I am sample.txt file")
# Reading from the file

with open("sample.txt", "r") as file:
    data = file.read()
    print(data)
































































