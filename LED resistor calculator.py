
print("     LED RESISTOR CALCULATOR")


Vs = float(input("Enter Supply Voltage (V): "))
Vf = float(input("Enter LED Forward Voltage (V): "))
I = float(input("Enter LED Current (mA): "))


if Vs <= Vf or I <= 0:
    print("Invalid input! Please check values.")

else:
    
    I = I / 1000

    
    R = (Vs - Vf) / I

    
    P = (Vs - Vf) * I

    print("\n----- CALCULATION RESULT -----")
    print("Required Resistance:", R, "Ohms")
    print("Resistor Power:", P, "Watts")
    print("Choose a suitable standard resistor.")

