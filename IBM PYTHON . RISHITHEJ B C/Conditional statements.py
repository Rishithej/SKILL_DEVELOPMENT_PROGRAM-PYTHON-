                                                        # simple if and else programs 
#1. WAP to check if number is even 
# n = int(input("Enter the number :"))
# if n % 2 == 0 :
#     print(f"{n} is even")
# else:
#     print(f"{n} is odd ")




# 2. WAP to check if the string is palindrome
# g = str(input("enter the string :"))
# if (g[-1::-1])==g:
#     print(f" the given string is plindrome : {g}")
# else:
#     print(f"not a palindrome")
    
# WAP to check if the character is vowel (dont write else block)
# vowel = 'aeiouAEIOU'
# char = input("Enter the character : ")
# if char in vowel :
#     print(f"{char} is a vowel")

# char = input("Enter the character : ")
# if char in 'aeiouAEIOU':
#     print(f"{char} is a vowel")




#4. WAPTC if character is uppercase
# char = input("Enter a charcter: ")
# if 65<=ord(char)<=90:
#     print(f"{char} is uppercase")
# else :
#     print(f"{char} is not uppercase")




# 5. WAPTC weather string is keyword or not 
# import keyword
# # v = str(input("Enter the string :"))
# if v in keyword.kwlist:
#     print(f'{v} is a keyword ')
# else:
#     print(f"{v} is not a keyword ")


#--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  #if - elif - else

# 1. WAPTC NUMBER IS POSITIVE , NEGATIVE , ZERO
# b = int(input("Enter the number :"))
# if b>0:
#     print(f"{b} is positive ")
# elif b<0:
#     print(f"{b} is negative ")
# else:
#     print(f"{b} is zero ")

#---------------------------------------------------------------------------------------------------------------------------------------------

# match-case
# 1. WAPTP numbers (1 to 3) in words
# num = int(input("Enter the number : "))
# match num:
#     case 1:
#         print('one')
#     case 2:
#         print('two')
#     case 3:
#         print('three')
#     case _ :
#         print('unmatched number') 

# 2. WAP TO BUILD A SIMPLE CALCULATOR=

# n1 = float(input('Enter the number : '))
# n2 = float(input('Enter the number : '))
# operator = input('Enter the operator (=,-,/,*) : ')
# match operator:
#     case '+':
#         print(f"{n1}+{n2}={n1+n2}")
#     case '-':
#         print(f"{n1}-{n2}={n1-n2}")
#     case '*':
#         print(f"{n1}*{n2}={n1*n2}")
#     case '/':
#         print(f"{n1}/{n2} ={n1/n2}")
#     case _ :
#         print('invalid operator') 

