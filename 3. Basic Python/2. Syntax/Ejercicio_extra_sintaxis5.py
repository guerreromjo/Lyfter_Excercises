temperature_celsius = float(input("Enter the temperature in Celsius: "))

temperature_fahrenheit = (temperature_celsius * 9/5) + 32
temperature_kelvin = temperature_celsius + 273.15

print(f"The temperature in Fahrenheit is: {temperature_fahrenheit}°F")
print(f"The temperature in Kelvin is: {temperature_kelvin}K")
