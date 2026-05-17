# 1. Write a program to print your details (name , age,gender)
# Take input, store in variable then print
#name = input("Enter the name :")
#age = int(input("Enter the age :"))
#gender = input("Enter the Gender :")
#print(name,age,gender)

#print("Name:",name)
#print("Age:",age)
#print("Gender:",gender)

#print(f"Name :{name} ,Age: {age} ,Gender:{gender}")


# 2. wap to find the square of a number
# Output ;square of 5 is : 25
#a= int(input("Enter the number to find the square:"))
#print(f"square of {a} is : {a**2}")


# 3. WAPTF area of rectangle 
# l = float(input("Enter the length of rectangle :" ))
# b = float(input("Enter the breadth of the rectangle :"))
# area = l*b
# print(f"the are of the rectangle is : {area}")


# 4. WAP to reverse the string ()
# s = input("Enter string to reverse : ")
# print(s[-1::-1])


#5. wapt swap 2 numbers (with temproary variable)
x = int(input("Enter the first digit : "))
y = int(input("Enter the second digit : "))
print(f"the numbers before swapping x:{x} , y: {y}")
# c = x
# x = y
# y = c
# print(f"The swapped numbers are x : {x} , y : {y}")

# without temp variable 
#a,b = b, a 

# using arithmetic operator
x=x+y
y=x-y
x=x-y
print(f"The swapped numbers are x : {x} , y : {y}")
