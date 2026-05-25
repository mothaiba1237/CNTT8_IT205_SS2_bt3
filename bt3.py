# (1) PHAN TICH VA THIET KE GIAI PHAP

# INPUT:
# - patient_name (string)
# - patient_age (int)

# OUTPUT:
# - Phieu kham benh hoac thong bao loi

# GIAI PHAP:
# - Kiem tra du lieu loi truoc
# - Neu hop le moi phan luong bang if-elif-else

# THUAT TOAN:
# 1. Nhap ten va tuoi
# 2. Kiem tra ten rong hoac tuoi khong hop le
# 3. Neu loi -> Bao loi va ket thuc
# 4. Neu hop le -> Phan loai:
#    - < 6 tuoi -> Uu tien benh nhi
#    - >= 80 tuoi -> Uu tien nguoi cao tuoi
#    - Con lai -> Kham thuong
# 5. In phieu kham



# (2) TRIEn KHAI CODE

patient_name = input("Nhap ho ten benh nhan: ")
patient_age = int(input("Nhap tuoi: "))

# KIEM TRA EDGE CASES

if patient_name.strip() == "" or patient_age < 0 or patient_age > 150:
    print("LOI: Ten hoac tuoi khong hop le!")

else:

    # PHAN LOAI BENH NHAN

    if patient_age < 6:
        result = "UU TIEN: Benh nhi"

    elif patient_age >= 80:
        result = "UU TIEN: Nguoi cao tuoi"

    else:
        result = "KHAM THUONG"

    # IN PHIEU KHAM

    print("\n===== PHIEU KHAM =====")
    print("Ten:", patient_name)
    print("Tuoi:", patient_age)
    print("Ket qua:", result)