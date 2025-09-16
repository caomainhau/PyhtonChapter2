#caomanhhau@gmail.com Sat Jan 5 09:14:16
data = input("Nhap thong tin email cua ban: ")
Start_position = data.find("@")
End_position = data.find(" ", Start_position)
host = data[Start_position +1 : End_position]
print(host)
