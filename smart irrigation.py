
print("     SMART IRRIGATION SYSTEM")


# Get soil moisture level
moisture = int(input("Enter soil moisture (0-100): "))

# Check moisture level
if moisture < 0 or moisture > 100:
    print("Invalid moisture value!")

elif moisture < 30:
    print("Soil condition: DRY")
    print("Water Pump: ON")
    print("Irrigation is started.")

elif moisture < 60:
    print("Soil condition: MODERATE")
    print("Water Pump: OFF")
    print("Monitor soil moisture.")

else:
    print("Soil condition: WET")
    print("Water Pump: OFF")
    print("No irrigation required.")
