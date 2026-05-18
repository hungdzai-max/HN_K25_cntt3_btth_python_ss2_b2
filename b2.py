print("--- BLOOD DONOR SCREENING SYSTEM ---")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# Hệ thống kiểm tra điều kiện hiến máu (Đã sửa lỗi toán tử logic)
if donor_age >= 18 and donor_weight >= 50:
    # Chỉ khi thỏa mãn ĐỒNG THỜI cả hai điều kiện mới được duyệt
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    # Trường hợp không đủ điều kiện: Phân tích và nêu rõ lý do cụ thể
    print("Result: NOT ELIGIBLE. Thank you for your interest.")
    print("Reason(s) for rejection:")
    
    if donor_age < 18:
        print("- Age must be 18 or older (Current: {} years old).".format(donor_age))
        
    if donor_weight < 50:
        print("- Weight must be 50 kg or heavier (Current: {} kg).".format(donor_weight))
