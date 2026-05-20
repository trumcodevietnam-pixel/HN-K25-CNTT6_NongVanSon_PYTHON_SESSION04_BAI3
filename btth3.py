# CHỨC NĂNG 1: Nhập tổng số lượng hóa đơn trong ca
total_invoices = int(input("Nhập số lượng hóa đơn trong ca: "))

# Khởi tạo các biến để lưu giá trị lớn nhất (Max) và nhỏ nhất (Min)
max_invoice = ''
min_invoice = ''
# CHỨC NĂNG 2: Lặp và nhập giá trị cho từng hóa đơn
for i in range(1, total_invoices + 1):
    invoice_value = int(input(f"Nhập giá trị hóa đơn thứ {i}: "))
    # CHỨC NĂNG 3: Tìm giá trị Max và Min
    if i == 1:
        max_invoice = invoice_value
        min_invoice = invoice_value
    else:
        if invoice_value > max_invoice:
            max_invoice = invoice_value
        if invoice_value < min_invoice:
            min_invoice = invoice_value
print("--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print(f"Hóa đơn có giá trị cao nhất: {max_invoice} VND")
print(f"Hóa đơn có giá trị thấp nhất: {min_invoice} VND")