import random
import string

lower_case = string.ascii_lowercase
upper_case = string.ascii_uppercase
numbers    = string.digits
special_chars = string.punctuation

all = lower_case + upper_case + numbers + special_chars

while True:
    try:
        lenght = int(input('\nEnter the lenght of password: '))
        for i in range(lenght):
            password = ''.join(random.sample(all, lenght))
        print(f'\nPassword: {password}')
        break
    except ValueError:
        print('\nInvalid input. Please enter a valid number.')


# ____________________________________THE-END____________________________________
# Created by: Izram khan
# Date: 23-Oct-2025
