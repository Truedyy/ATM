# Ask The User To Enter A Number
try:
    number = int : (input("Please enter a number:")) convert input to integer
    if number % 2 == 0: 
          print("The number is even.")
    else:
         print("The number is odd.")
except ValueError:
         print("Invalid input. Please enter a valid integer only.")