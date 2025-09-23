import math
a = float(input("Nhập cạnh a: "))
b = float(input("Nhập cạnh b: "))
C = float(input("Nhập góc xen giữa C: "))
print("Diện tích hình tam giác: ", 0.5 * a * b * math.sin(math.radians(C)))