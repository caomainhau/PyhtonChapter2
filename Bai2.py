#caomanhhau@gmail.com
email = input("Nhập email cua ban :")
position = email.find('@')
host = email[position+1:]
print("Host cua ban la :", host)