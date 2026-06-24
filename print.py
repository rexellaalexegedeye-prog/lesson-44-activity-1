city = input("Enter your city name:")
temp = float(input("Enter today's temperature in C:"))

if temp > 35:
    print("Warning: it is a very hot day")

if temp > 30:
    print("Great day to go outside!")

else:
    print("Grab a jacket before you go out!")

if temp > 35:
    print("Weather: Scorching hot!")
elif temp > 30:
    print("Weather: Warm and Sunny")
elif temp > 15:
    print("Waether: Cool and breezy")
else:
    print("Weather: Cold - stay warm!")


import datetime
import calendar

now = datetime.datetime.now()
print("City:", city)
print("Time now:", now)

print(calendar.calendar(now.year))
