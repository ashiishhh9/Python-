principal = float(input("Enter principal amount: "))
rate = float(input("Enter rate of interest: "))
time = float(input("Enter time (in years): "))

# amount = principal * (1 + rate/100) ** time
amount = principal * pow((1 + rate/100) , time)
print(f"Total Amount is {amount}")

compound_interest = amount - principal
print(f"Compound Interest is {compound_interest}")