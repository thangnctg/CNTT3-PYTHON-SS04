sl = int(input("Nhập số lượng hóa đơn trong ca: "))

maxhd = -1
minhd = 9999999999

for i in range(1, sl + 1):
    tien = int(input(f"Nhập giá trị hóa đơn thứ {i}: "))
    
    if tien > maxhd:
        maxhd = tien
    if tien < minhd:
        minhd = tien

print("--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print("Hóa đơn có giá trị cao nhất:", maxhd, "VND")
print("Hóa đơn có giá trị thấp nhất:", minhd, "VND")