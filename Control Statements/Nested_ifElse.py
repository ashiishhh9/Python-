marks = float(input("Enter your marks: "))

if marks >= 60:
    print("Congrats, you has passed the exam!")

    if marks >= 90:
        print("Your grade is A")
    elif 80 <= marks < 90:
        print("Your grade is B")
    elif 70 <= marks < 80:
        print("Your grade is C")
    else:
        print("Your grade is D")
else:
    print("You have failed, study hard next time")