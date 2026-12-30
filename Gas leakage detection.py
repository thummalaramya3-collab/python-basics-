
print("   GAS LEAKAGE DETECTION SYSTEM")

gas_level = int(input("Enter gas level (0-100): "))

if gas_level < 0 or gas_level > 100:
    print("Invalid gas level!")

elif gas_level >= 50:
    print("WARNING! Gas leakage detected!")
    print("Buzzer: ON")
    print("Alert: Take safety precautions.")

else:
    print("Gas level is normal.")
    print("Buzzer: OFF")

