# usersage = int(input("Enter your age: "))

# movieday = str(input("Enter the day: ").capitalize())

# if (usersage < 18 and movieday == "Wednesday"):
#     print("The Price of the ticket for children is $6")
# elif (usersage >= 18 and movieday == "Wednesday"):
#     print("The price of the ticket for adult is $10")
# else:
#     print("The price of the ticket for adult is $12 and for children is $8")


age = 26

day = "Wednesday"

price = 12 if age >= 18 else 8

if day == "Wednesday":
    price = price - 2

print(f"Print price for you is ${price}")