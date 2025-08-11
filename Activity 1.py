# This program changes a normal number into binary

# 1. Ask the user for a number
number = int(input("Type your number here: "))

 # Start with an empty answer
binary_number = ""

#  Keep doing this until the number becomes 0
while number > 0:
    # Find the last binary digit (remainder when dividing by 2)
    last_digit = number % 2
    
    # Put this digit at the start of our answer
    binary_number = str(last_digit) + binary_number
    
    # Throw away the last digit by dividing by 2 (whole number only)
    number = number // 2

# 4. Show the final binary number
print("Your number in binary is:", binary_number)
