name = input ("What is your name?:")
age = int(input("How old are you?:"))

for i in range(3): # for every entiger between one and three
        print(f"{name}")

if age >=18: # if age is greater or equal to 18 print the below statement
    print(f"Hello {name}, you are allowed to vote")
if age <18 : #or if age is lesser than 18
    print(f"Hello {name}, you are not allowed to vote")
else: # or else print the below statement
    print(f"Hello {name}, you are underage")

# call the function
if __name__ == "__main__":
 check_age_and_print()