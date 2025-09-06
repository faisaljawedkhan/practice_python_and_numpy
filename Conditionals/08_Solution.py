password = input("Enter your password: ")

length_pass = len(password)

if length_pass < 6:
    print("Weak Password")
elif length_pass <= 10:
    print("Medium Password")
else:
    print("Strong Password")
