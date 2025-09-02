def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def celsius_to_kelvin(c):
    return c + 273.15

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def fahrenheit_to_kelvin(f):
    return (f - 32) * 5/9 + 273.15

def kelvin_to_celsius(k):
    return k - 273.15

def kelvin_to_fahrenheit(k):
    return (k - 273.15) * 9/5 + 32


while True:
    print("\n🌡️ Temperature Conversion Program")
    print("1. Convert from Celsius")
    print("2. Convert from Fahrenheit")
    print("3. Convert from Kelvin")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        c = float(input("Enter temperature in Celsius: "))
        print(f"{c}°C = {celsius_to_fahrenheit(c):.2f}°F")
        print(f"{c}°C = {celsius_to_kelvin(c):.2f}K")

    elif choice == "2":
        f = float(input("Enter temperature in Fahrenheit: "))
        print(f"{f}°F = {fahrenheit_to_celsius(f):.2f}°C")
        print(f"{f}°F = {fahrenheit_to_kelvin(f):.2f}K")

    elif choice == "3":
        k = float(input("Enter temperature in Kelvin: "))
        print(f"{k}K = {kelvin_to_celsius(k):.2f}°C")
        print(f"{k}K = {kelvin_to_fahrenheit(k):.2f}°F")

    elif choice == "4":
        print("Exiting program... Goodbye! 👋")
        break

    else:
        print("Invalid choice! Please select between 1-4.")
