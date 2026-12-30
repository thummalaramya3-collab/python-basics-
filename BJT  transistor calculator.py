
print("    BJT TRANSISTOR CALCULATOR")

ib = float(input("Enter Base Current (in microampere): "))
beta = float(input("Enter Current Gain (Beta): "))


ib = ib / 1000000
ic = beta * ib

ie = ib + ic

print("\n------ RESULTS ------")
print("Base Current (IB) =", ib * 1000000, "uA")
print("Collector Current (IC) =", ic * 1000, "mA")
print("Emitter Current (IE) =", ie * 1000, "mA")
print("Current Gain (Beta) =", beta)

