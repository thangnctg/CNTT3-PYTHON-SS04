masobian = 79
soluot = 1
thang = False

while soluot <= 5:
    print("Lượt đoán", soluot, "- Nhập số của bạn: ", end="")
    nhapvao = int(input())
    
    if nhapvao == masobian:
        print("=> Chúc mừng! Bạn đã đoán chính xác mã số may mắn!")
        thang = True
        break
    
    if nhapvao > masobian:
        print("=> Gợi ý: Số của bạn lớn hơn mã số may mắn!")
    else:
        print("=> Gợi ý: Số của bạn nhỏ hơn mã số may mắn!")
    
    soluot = soluot + 1

if thang == False:
    print("=> Bạn đã hết lượt! Chúc may mắn lần sau.")

print("--- TRÒ CHƠI KẾT THÚC ---")