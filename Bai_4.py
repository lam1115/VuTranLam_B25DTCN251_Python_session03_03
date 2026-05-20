while True:
    emloyee = int(input("Vui lòng nhập số nhân sự mới trong tháng này: "))
    if emloyee <= 0:
        print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0.")
    else:
        print(
            f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {emloyee} nhân sự mới!"
        )
        print("--- CHƯƠNG TRÌNH KẾT THÚC ---")
        break
