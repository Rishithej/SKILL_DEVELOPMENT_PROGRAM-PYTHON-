import re

# re.match(pattern,string):- Treies to match the pattern at the start of the string. returns none if no match i found 
# example
# dig = re.match(r'\d','34python')


#match the phone number
#"123-456-7890"

# pattern = r"\d{3}-\d{3}-{4}"
# text = "my number is 1234-456-7890"
# number = re.search(pattern , text).group()
# print(number)    #output:123-456-7890

#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# match email ID

text = "Contact us at support@email.com for futher info"
email_pattern = r"[a-zA-z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"

email = re.search(email_pattern,text).group()
print(email)             #Output=support@email.com


