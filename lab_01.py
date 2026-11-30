vehicle_type = input("Enter vehicle type: ")
vehicle_number = input("Enter vehicle number: ")
hours = int(input("Enter parking duration in hours: "))

if vehicle_type.lower() == "two-wheeler":
    rate = 20
elif vehicle_type.lower() == "four-wheeler":
    rate = 50
elif vehicle_type.lower() == "heavy vehicle":
    rate = 100
else:
    rate = 0

fee = rate * hours
