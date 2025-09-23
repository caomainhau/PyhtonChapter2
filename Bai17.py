import math
T = float(input("Nhiệt độ không khí: "))
V = float(input("Tốc độ gió: "))
print("Chỉ số gió lạnh là: ", 13.12 + 0.6215 * T - 11.37 * math.pow(V, 0.16) + 0.3965 * math.pow(T, 0.16) )