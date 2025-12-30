height=float(input("enter your height in cms:"))
weight=float(input("enter your weight in kgs:"))
bmi=weight/(height/100)**2
print("your bmi is:",bmi)
if bmi<=18.5:
    print("you are underweight")
elif bmi<=24.9:
    print("you are healthy")
elif bmi<=29.9:
    print("you are over weight")
elif bmi<=34.9:
    print("you are severely overweight")
else:
    print("you are obese")