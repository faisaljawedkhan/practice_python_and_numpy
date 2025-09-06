studentnumber = int(input("Enter your score: "))

if studentnumber > 100:
    print("Please check your grade again")
    exit()

if studentnumber >= 90:
    print("A Grade")
elif studentnumber >= 80:
    print("B Grade")
elif studentnumber >= 70:
    print("C Grade")
elif studentnumber >= 60:
    print("D Grade")
else:
    print("F Grade")
