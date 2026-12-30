
print("     LED RESISTOR CALCULATOR")

# Get input values
Vs = float(input("Enter Supply Voltage (V): "))
Vf = float(input("Enter LED Forward Voltage (V): "))
I = float(input("Enter LED Current (mA): "))

# Check input values
if Vs <= Vf or I <= 0:
    print("Invalid input! Please check values.")

else:
    # Convert mA into Amperes
    I = I / 1000

    # Calculate resistance
    R = (Vs - Vf) / I

    # Calculate resistor power
    P = (Vs - Vf) * I

    print("\n----- CALCULATION RESULT -----")
    print("Required Resistance:", R, "Ohms")
    print("Resistor Power:", P, "Watts")
    print("Choose a suitable standard resistor.")

