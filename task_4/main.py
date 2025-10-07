import math

x = float(input("Введите x: "))
y = float(input("Введите y: "))
z = float(input("Введите z: "))

b = math.sqrt (10 * ((x**1/3) + x**(y + 2))) * (math.asin(z)**2 - abs(x - y))
print(b)