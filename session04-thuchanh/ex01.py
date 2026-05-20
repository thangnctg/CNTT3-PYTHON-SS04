tien=int(input("Nhập tổng tiền hóa đơn ban đầu: "))

if tien >= 500000:
 giam = tien * 0.1
else:
 giam = 0

thanh_toan = tien - giam

print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print("Số tiền được giảm giá:", int(giam), "VND")
print("Tổng tiền khách phải trả:", int(thanh_toan), "VND")