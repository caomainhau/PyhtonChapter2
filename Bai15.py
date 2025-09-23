t0 = float(input("Nhiệt độ hiện tại của nước: "))
M = float(input("Khối lượng nước: "))
deltaT = 100 - t0
Q = M * 4.186 * deltaT
kWh = Q / (1 * 3600 * 1000)
cost = kWh * 8.9
print("Giá tiền điện để đung sối nước là: ", cost)



