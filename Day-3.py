#1. String Information Display
name=input("Enter full name:")
city=input("Enter city name:")
collegename=input("Enter college name:")
print(name)
print(len(name))
print(city)
print(len(city))
print(collegename)
print(len(collegename))
print("-----------------------")

#2. String Indexing and Slicing
word=input("Enter a word:")
print("First character:",word[0])
print("last character:",word[-1])
print("First three character:",word[0:3])
print("last three character:",word[-3:])
print("Reverse order:",word[::-1])
print("String length:",len(word))
print("-----------------------")

#3.String Operations
str1=input("Enter a word:")
str2=input("Enter a word:")
sum=str1+str2
repeat=5*str1
space=str1+" "+str2
upper=sum.upper()
lower=sum.lower()
print(sum)
print(repeat)
print(space)
print(upper)
print(lower)
print("-----------------------")

#4. Name Formatting Application 
name = input("Enter name: ")

strip = name.strip()
upper = strip.upper()
lower = strip.lower()
title = strip.title()
split = strip.split()
length = len(strip)

print("Cleaned name:", strip)
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Title case:", title)
print("Number of characters:", length)
print("First name:", split[0])
print("Last name:", split[-1])
print("-----------------------")

#5. Character and Word Counter
s = input("Enter a sentence: ")
s1 = s.lower()
print("Total characters:", len(s))
print("Total words:", len(s.split()))
print("Total spaces:", s.count(" "))
vowels = 0
consonants = 0
digits = 0
for ch in s1:
    if ch in "aeiou":
        vowels = vowels + 1
    elif ch.isalpha():
        consonants = consonants + 1
    elif ch.isdigit():
        digits = digits + 1

print("Total vowels:", vowels)
print("Total consonants:", consonants)
print("Total digits:", digits)
