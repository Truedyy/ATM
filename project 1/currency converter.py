print("--- Currency Converter ---")
print("1. USD to ZAR")
print("2. ZAR to USD")

choice = input("Choose option: ")

if choice == "1":
    usd = float(input("Enter USD: "))
    zar = usd * 18.5
    print(f"{usd} USD = {zar:.2f} ZAR")

elif choice == "2":
    zar = float(input("Enter ZAR: "))
    usd = zar / 18.5
    print(f"{zar} ZAR = {usd:.2f} USD")

else:
    print("Invalid option.")