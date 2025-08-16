height = float(input(("Enter Your Height in Centimetre ")))
weight = float(input(("Enter Your Weight in Kilogram ")))
bmi = weight / (height / 100) ** 2
print("Your BMI is ", bmi)
if bmi <= 18.4:
    print("You Are Underweight")
elif bmi <= 24.9:
    print("You Are Healthy")
elif bmi <= 29.9:
    print("You Are Overweight")
elif bmi <= 34.9:
    print("You Are Severely Overweight")
elif bmi <= 39.9:
    print("You Are Obese")
else:
    print("You Are Severely Obese")