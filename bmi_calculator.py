# Biomedical BMI Calculator
# Created by: Biomedical Engineering Student

print("================================")
print("   BIOMEDICAL BMI CALCULATOR")
print("================================")

name = input("Enter your name: ")

weight = float(input("Enter your weight (kg): "))
height = float(input("Enter your height (cm): "))

if weight <= 0 or height <= 0:
    print("Please enter valid measurements.")

else:
    height_m = height / 100

    bmi = weight / (height_m ** 2)

    print("\n------ BMI REPORT ------")
    print("Patient Name:", name)
    print("BMI Value:", round(bmi, 2))

    if bmi < 18.5:
        print("Category: Underweight")

    elif bmi < 25:
        print("Category: Normal weight")

    elif bmi < 30:
        print("Category: Overweight")

    else:
        print("Category: Obesity")

    print("------------------------")
    print("Thank you for using our calculator!")
