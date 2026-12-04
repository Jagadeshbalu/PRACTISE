#1. Mathematical Operations Calculator
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)
print("Division:", num1 / num2)
print("Floor Division:", num1 // num2)
print("Modulus:", num1 % num2)
print("Exponentiation:", num1 ** num2)
print("-------------------------")

#2. Number Comparison Program
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print("First number is greater:", num1 > num2)
print("First number is less:", num1 < num2)
print("Both numbers are equal:", num1 == num2)
print("Both numbers are not equal:", num1 != num2)
print("First number is greater than or equal:", num1 >= num2)
print("First number is less than or equal:", num1 <= num2)
print("------------------------------")

#3.Assignment Operators Demonstration
num=50
print("Initial value:", num)

a=int(input("Enter addition value:"))
num += a
print("After addition:",num)

b=int(input("Enter subtraction value:"))
num -= b
print("After suntraction:",num)

c=int(input("Enter Multiplication value:"))
num *= c
print("After Multiplication:",num)

d=int(input("Enter division value:"))
num /= d
print("After division:",num)

e=int(input("Enter floor division value:"))
num //= e
print("After floor division:",num)

f=int(input("Enter modulud value:"))
num %= f
print("After modulus:",num)

g=int(input("Enter exponentiation value:"))
num **= g
print("After exponentiation:",num)
print("------------------------------")

#4. Student Eligibility Checker
age=int(input("Enter age:"))
percentage=int(input("Enter percentage:"))
annual_income=int(input("Enter annual_income:"))
if age >= 18 and age <= 25 and percentage >= 85 and annual_income <= 300000:
    print("Eligible")
else:
    print("Not eligible")
print("------------------------------")

#5. Membership Operators – Search Program
lan1 = input("Enter language 1: ")
lan2 = input("Enter language 2: ")
lan3 = input("Enter language 3: ")
lan4 = input("Enter language 4: ")
lan5 = input("Enter language 5: ")
languages = [lan1, lan2, lan3, lan4, lan5]
user = input("Enter language to search: ")
if user in languages:
    print("Language is available")
else:
    print("Language is not available")




