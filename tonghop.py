while True:
    staff = int(input("NHập số lượng nhân viên: "))

    for i in range(1, staff +1):
        name = input("Nhập vào tên nhân viên: ")
        ngay_lm = int(input("Số ngày đi làm: "))

        print("===THÔNG TIN NHÂN VIÊN===")
        print("     TÊN:", name)
        print("      Số này đi làm: ", ngay_lm)

        if ngay_lm < 20:
            print("Cần cải thiện chuyên cần")
        else:
            print("nhân viên chuyên cần tốt")

        chuong_tr = input("Tiếp tục chương trình(y/n): ")
        if chuong_tr.lower() == "n":
            print("Chương tình kết thúc")
            exit()
#