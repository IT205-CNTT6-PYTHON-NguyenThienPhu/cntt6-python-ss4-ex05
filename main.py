i = 0
total_revenue = 0
large_invoice = 0
while True:
    value_invoice = int(input(f"khách hàng {i+1} - Nhập giá trị hóa đơn:"))
    i+=1
    if(value_invoice > 1000000):
        large_invoice +=1
    your_choice = input("bạn có muốn nhập tiếp không? (Y/N)")
    if(your_choice == "N" or your_choice == "N"):
        break
print("Tổng số hóa đơn đã xử lý: ", count)
print("Tổng doanh thu ngày hôm nay", total_revenue)
print("Số hóa đơn lớn hơn(>= 1000000)", large_invoice)
