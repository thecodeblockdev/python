from math import expm1

# print("Hello")
#
# try:
#     print(10 / 0)
# except ZeroDivisionError:
#     print("Oops you are trying to divide by 0")
#
# print("Hello")

# Handling Multiple Errors

# try:
#     number = int(input("Enter a number "))
#     result = 100 / number
#     print("Result:", result)
# except ZeroDivisionError:
#     print("Oops you are trying to divide by 0")
# except ValueError:
#     print("No Alphabet allowed, Only Numbers")


# else and finally

# try:
#     number = int(input("Enter a number "))
#     result = 100 / number
#     print("Result:", result)
# except ZeroDivisionError:
#     print("Oops you are trying to divide by 0")
# except ValueError:
#     print("No Alphabet allowed, Only Numbers")
# else:
#     print("Divison Successfull! Result Printed")
# finally:
#     print("Congrats and the program ran")


# Own Errors
# def withraw_money(amount):
#     if amount < 0:
#         raise ValueError("Amount Must be greater than 0")
#     print(f"Withdrawing amount ${amount}")
#
# withraw_money(100)





def read_file(filename):
    try:
        with open(filename, "r") as f:
            data = f.read()
            print("File Content: ", data)
    except FileNotFoundError:
        print("File not found")
    except PermissionError:
        print("You have no permission to access the content")

    finally:
        print("File Operation Successful")

read_file("data2.txt")















