def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

print("Harorat aylantirgich")
print("1 → Celsiusdan Fahrenheitga")
print("2 → Fahrenheitdan Celsiusga")

tanlov = input("Tanlang (1 yoki 2): ")

if tanlov == "1":
    c = float(input("Celsius haroratni kiriting: "))
    f = celsius_to_fahrenheit(c)
    print(f"{c}°C → {f:.1f}°F")
    
elif tanlov == "2":
    f = float(input("Fahrenheit haroratni kiriting: "))
    c = fahrenheit_to_celsius(f)
    print(f"{f}°F → {c:.1f}°C")
    
else:
    print("Faqat 1 yoki 2 tanlang!")
