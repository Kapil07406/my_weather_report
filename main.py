# ================================
#  MY WEATHER MONITOR
#  File: my-weather-monitor.py
# ================================


# PART 1 - USER INPUT
city = input("Enter your city: ")
temperature = float(input("Enter current temperature (°C): "))


# PART 2 - if STATEMENT
if temperature >= 40:
    print("Alert: Heat wave conditions!")


# PART 3 - if-else
if temperature >= 30:
    print("It's a good day for cold drinks.")
else:
    print("The weather is pleasant today.")


# PART 4 - if-elif-else
if temperature >= 40:
    print("Weather Status: Extremely Hot")
elif temperature >= 30:
    print("Weather Status: Hot")
elif temperature >= 20:
    print("Weather Status: Pleasant")
else:
    print("Weather Status: Cold")


# PART 5 - datetime MODULE
import datetime
import calendar

current_time = datetime.datetime.now()

print("Location:", city)
print("Current Date & Time:", current_time)

print(calendar.calendar(current_time.year))