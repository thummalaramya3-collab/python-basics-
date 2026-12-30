print("   PN JUNCTION DIODE")

voltage = float(input("Enter diode voltage (V): "))

if voltage < 0:
    print("Diode is in Reverse Bias")
    print("Very small reverse current flows.")

elif voltage == 0:
    print("Diode is Unbiased")
    print("No net current flows.")

elif voltage < 0.7:
    print("Diode is in Forward Bias")
    print("Diode is not fully conducting.")

else:
    print("Diode is in Forward Bias")
    print("Diode is conducting.")

