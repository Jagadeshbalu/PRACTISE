#1.print statements
print("My name is B.Jagadesh")
print("My age is:22")
print("My qualification is:Btech")
print("Gitam University")
print("---------------------------")

#2.Student marks calculator
name=input("Enter student name:")
sub1=int(input("Enter marks in sub1:"))
sub2=int(input("Enter marks in sub2:"))
sub3=int(input("Enter marks in sub3:"))
sub4=int(input("Enter marks in sub4:"))
sub5=int(input("Enter marks in sub5:"))
total=sub1+sub2+sub3+sub4+sub5
average=total/5
print("\nStudent Marks Report")
print("Student name:",name)
print("sub1:",sub1)
print("sub2:",sub2)
print("sub3:",sub3)
print("sub4:",sub4)
print("sub5:",sub5)
print("Total Marks:",total)
print("Average Marks:",average)
print("---------------------------")

#3. Personal Profile Generator
name=input("Enter name:")
age=input("age:")
city=input("city:")
print("name",name)
print("age",age)
print("city",city)
print("---------------------------")

#4.Shopping Bill Generator
product1_name=input("Enter product 1 name:")
quantity1=int(input("Enter quantity:"))
price1=float(input("Enter price:"))
cost1 = quantity1 * price1

product2_name=input("Enter product 2 name:")
quantity2=int(input("Enter quantity:"))
price2=float(input("Enter price:"))
cost2 = quantity2 * price2

product3_name=input("Enter product 3 name:")
quantity3=int(input("Enter quantity:"))
price3=float(input("Enter price:"))
cost3 = quantity3 * price3

product4_name=input("Enter product 4 name:")
quantity4=int(input("Enter quantity:"))
price4=float(input("Enter price:"))
cost4 = quantity4 * price4

product5_name=input("Enter product 5 name:")
quantity5=int(input("Enter quantity:"))
price5=int(input("Enter price:"))
cost5 = quantity5 * price5

total=cost1+cost2+cost3+cost4+cost5

print(product1_name, ":", cost1)
print(product2_name,":",cost2)
print(product3_name,":",cost3)
print(product4_name,":",cost4)
print(product5_name,":",cost5)

print("Total Bill Amount:", total)
print("----------------------------")

#5. Employee Salary Calculator
empid=int(input("Enter employee id:"))
name=input("Enter name:")
dep=input("Enter department:")
basicsalary=float(input("Enter Basic Salary:"))
HRA=basicsalary *20/100
DA=basicsalary *10/100
grosssalary=basicsalary+HRA+DA
print("Employee ID:",empid)
print("Employee Name:",name)
print("Employee dep:",dep)
print("Employee basicsalary:",basicsalary)
print("hra(20%):",HRA)
print("da:(10%):",DA)
print("Gross Salary:",grosssalary)
