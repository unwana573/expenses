# print ("Pick option")

print ("1. CM to M")
print ("2. MIN to H")
print ("3. M to KM")
print ("4. G to KG")
print ("5. ML to L")
print("6. Meters to Inches")
print("7. Grams to Kilograms")
print("8. Fahrenheit to Celsius")
print("9. Miles to Kilometers")
print("10. Milliliters to Liters")

choice = int(input("pick option (1-10:) "))

if choice == 1 :
    cm = float(input("Enter value for cm"))
    m = cm/100
    print ("Result in centimeters", cm)

elif choice == 2 :
    min = float(input("Enter value for min"))
    h = min/60
    print ("Result in minutes", min)

elif choice == 3 :
    m = float(input("Enter value for m"))
    km = m/1000
    print ("Result in meters", m)

elif choice == 4 :
    g = float(input("Enter value for g"))
    kg = g/1000
    print ("Result in grams", g)

elif choice == 5 :
    ml = float(input("Enter value for ml"))
    L = ml/1000
    print ("Result in liters", L)

if choice == 6:
    m = float(input("Enter value in meters: "))
    inches = m * 39.3701
    print("Result in inches:", inches)

elif choice == 7:
    g = float(input("Enter value in grams: "))
    kg = g / 1000
    print("Result in kilograms:", kg)

elif choice == 8:
    f = float(input("Enter temperature in Fahrenheit: "))
    c = (f - 32) * 5/9
    print("Result in Celsius:", c)

elif choice == 9:
    miles = float(input("Enter value in miles: "))
    km = miles * 1.609
    print("Result in kilometers:", km)

elif choice == 10:
    ml = float(input("Enter value in milliliters: "))
    l = ml / 1000
    print("Result in liters:", l)

else:
    print("Invalid choice! Please select a number between 1 and 10.")


# Unit_converter = int(input ("cm to m"))
# def cm_to_m(cm) :
#     return cm / 100

# print ("Result in meters:", cm_to_m,"cm")

# Unit_converter = int(input ("kg to g"))
# def kg_to_g(kg) :
#     return kg / 1000

# print ("Result in meters:", kg_to_g,"kg")

# Unit_converter = int(input ("m to km"))
# def m_to_km(m) :
#     return m / 100

# print ("Result in meters:", m_to_km,"km")