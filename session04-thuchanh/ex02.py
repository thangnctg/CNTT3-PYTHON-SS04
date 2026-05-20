tong = 0
dem = 0

for i in range(1, 8):
    ngay = int(input(f"Nhập doanh thu Ngày {i}: "))
    tong = tong + ngay
    if ngay >= 5000000:
        dem = dem + 1

tb = tong / 7

print("--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print("Tổng doanh thu cả tuần:", tong, "VND")
print("Doanh thu trung bình mỗi ngày:", int(tb), "VND")
print("Số ngày đạt doanh thu mục tiêu (>= 5,000,000 VND):", dem, "ngày")