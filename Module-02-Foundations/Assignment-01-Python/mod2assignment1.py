while True:
    user_input = input("Enter a temperature in Celsius: ").strip()

    if user_input == "":
        print("Error: Please enter a temperature.")
        continue

    try:
        Celsius = float(user_input)

        Fahrenheit = (Celsius * 9 / 5) + 32

        print("\nTemperature Conversion Results")
        print("------------------------------")
        print(f"Celsius: {Celsius:.2f}°C")
        print(f"Fahrenheit: {Fahrenheit:.2f}°F")

        message = "temperature conversion successful"

        print(message.upper())
        print(f"Number of words in message: {len(message.split())}")

        break

    except ValueError:
        print("Invalid input! Please enter a number.")

print("\nThank you for using the Temperature Converter!")
