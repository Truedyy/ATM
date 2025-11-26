def devide_nums():
    try:
        num = int(input("Enter the numerator :"))
        den = int(input("Enter the denominator :"))
        res = num / den
    except ZeroDivisionError:
        print("Error : Cannot divide by zero")
    except ValueError:
        print("Eroor : Please enter valid integers ")
    else:
        print("Result :",res)
    finally:
        print("Execution completed.")
divide_nums()