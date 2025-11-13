import os

def menu():
    print(50*'=')
    print('Temperature Conversion Program'.center(50))
    print(50*'=')
    print('Choose temperature unit:\n1. Celsius\n2. Reamur\n3. Fahrenheit\n4. Kelvin')
    

def celsius():
    print(10*'=', 'Celsius to Other Units', 10*'=')
    celsius = float(input("Enter temperature in Celsius: "))
    reamur = 4/5 * celsius
    print(f"Temperature in Reamur: {reamur:.2f}°")
    fahrenheit = (9/5 * celsius) + 32
    print(f"Temperature in Fahrenheit: {fahrenheit:.2f}°")
    kelvin = celsius + 273.15
    print(f"Temperature in Kelvin: {kelvin:.2f}°")
    return celsius

def reamur():
    print(10*"=", "Reamur to Other Units", 10*"=")
    reamur = float(input("Enter temperature in Reamur: "))
    celsius = 5/4 * reamur
    print(f"Temperature in Celsius: {celsius:.2f}°")
    fahrenheit = (9/4 * reamur) + 32
    print(f"Temperature in Fahrenheit: {fahrenheit:.2f}°")
    kelvin = (5/4 * reamur) + 273.15
    print(f"Temperature in Kelvin: {kelvin:.2f}°")
    return reamur

def fahrenheit():
    print(10*"=", "Fahrenheit to Other Units", 10*"=")
    fahrenheit = float(input("Enter temperature in Fahrenheit: "))
    celsius = 5/9 * (fahrenheit - 32)
    print(f"Temperature in Celsius: {celsius:.2f}°")
    reamur = 4/9 * (fahrenheit - 32)
    print(f"Temperature in Reamur: {reamur:.2f}°")
    kelvin = 5/9 * (fahrenheit - 32) + 273.15
    print(f"Temperature in Kelvin: {kelvin:.2f}°")
    return fahrenheit

def kelvin():
    print(10*"=", "Kelvin to Other Units", 10*"=")
    kelvin = float(input("Enter temperature in Kelvin: "))
    celsius = kelvin - 273.15
    print(f"Temperature in Celsius: {celsius:.2f}°")
    reamur = 4/5 * (kelvin - 273.15)
    print(f"Temperature in Reamur: {reamur:.2f}°")
    fahrenheit = (9/5 * (kelvin - 273.15)) + 32
    print(f"Temperature in Fahrenheit: {fahrenheit:.2f}°")
    return kelvin

while True:
    os.system("cls" if os.name == "nt" else "clear")
    menu()
    choice = int(input("Enter your choice: "))
    match choice:
        case 1:
            celsius()
        case 2:
            reamur()
        case 3:
            fahrenheit()
        case 4:
            kelvin()
        case _:
            print("Invalid choice, please try again!")
    again = input("Do you want to continue? [y/n]: ").lower()
    match again:
        case "n":
            break
print("Program finished.\nThank you!")
