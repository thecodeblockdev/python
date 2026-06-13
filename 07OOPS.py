# Class

class Car:
    def __init__(self, brand, year, color):
        self.brand = brand
        self.year = year
        self.color = color

    def print_details(self):
        print(f"{self.brand} manufactured in {self.year} color is {self.color}")

    # Methods
    def start_engine(self):
        print(f"{self.brand}'s engine started")


# Create many cars using this Car Class

toyota_car = Car("Toyota", "2024", "black")
# toyota_car.start_engine()
# toyota_car.print_details()

# print("=======")

# Tesla Car

tesla_car = Car("tesla", "2025", "red")

# tesla_car.print_details()
# tesla_car.start_engine()


# Instance = tesla, toyota these are instances created using the Car class


tata = Car("tata", "2025", "White")
# tata.print_details()
# tata.start_engine()





# Inheritence



# Accesing some defined data from a parent class

# class Parent:
#     def __init__(self, property, bankbalance):
#         self.property = property
#         self.bankbalance = bankbalance
#
#
# class Child:
#     def __init__(self, property, bankbalance):
#         self.property = property
#         self.bankbalance = bankbalance
#
#
#
# # DRY code ()


class Customer:
    def __init__(self, name, phonenumber):
        self.name = name
        self.phonenumber = phonenumber

    def show_details(self):
        print(f"Customer Details : {self.name}, {self.phonenumber}")


# customerAlice = Customer("Alice", "+9187656815738")
#
# customerAlice.show_details()


class PremiumCustomer(Customer):
    def __init__(self, name, phonenumber, discount):
        super().__init__(name, phonenumber)
        self.discount = discount

    def show_details(self):
#         Overide to include discounted bill
        super().show_details()
        print(f"Dicount data :{self.name}, {self.phonenumber}, {self.discount}")


premium_cutomer = PremiumCustomer("Ankit", "+91787766", "30%")
# premium_cutomer.show_details()

# Encapsulation

# A banking system

class BankAcoount:
    def __init__(self, account_holder, initial_balance):
        self.__account_holder = account_holder
        self.__balance = initial_balance # encapsulated(private)

    # deposit
    def deposit(self, amount):
        if amount > 0:
            # self.__balance = self.__balance + amount
            self.__balance += amount
            print(f"Deposited {amount}")
        else:
            print("Deposit amount must be greater than 0")

    # withdraw

    def withdraw(self, amount):
        # if 0 < amount <= self.__balance:
        # -1 and 1001
        if (amount > 0) and (amount <= self.__balance):
            # self.__balance = self.__balance - amount
            self.__balance -= amount
            print(f"Withdraw {amount}")
        else:
            print("Insufiicient balance or invalid amount")

    def get_balance(self):
        return self.__balance



# Using this class
my_account = BankAcoount("Ankit", 10000)

# my_account.deposit(2000)
# my_account.withdraw(10000)
# my_account.deposit(-10)
# my_account.withdraw(2001)

# print("Current balance", my_account.get_balance())


# 🔥 Trying to break encapsulation
# print(my_account.__balance)  # ❌ will give AttributeError

# _BankAccount__balance
#
#
#
# __balance to _ClassName_balance
#
# self.__balance
#
# self._BankAccount__balance

# print(my_account._BankAcoount__balance)



# Polymorphism

class Dog:
    def make_sound(self):
        return "Wooffff!!"

class Cat:
    def make_sound(self):
        return "Meowwww!!"

class Cow:
    def make_sound(self):
        return "Mooooooo!!"


def make_animal_sound(animal):
    print(animal.make_sound())


dog = Dog()

make_animal_sound(dog)

cow = Cow()
make_animal_sound(cow)




























