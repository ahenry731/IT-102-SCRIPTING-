'''
This is just a prompt for user name,
then print hello and a positive affirmation
'''


#Prompt the user
guest_name = input("What is your name? ")

#This is to say hello
print("Hello,", guest_name)

#Print a positive affirmation
print("Today is going to be a great day!")

#Prompt user for their age
guest_age = input("How old are you? ")

#Print age in 2 years
number = 2
older_age = (int(guest_age) + number)
print("In 2 years, you will be",older_age,"years old.")