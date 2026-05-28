# Câu 1

price = int(input("Hãy nhập đơn giá:"))
quantity = int(input("Hãy nhập vào số lượng:"))

total = price * quantity

if(total>=1000000):
    total = total * 0.9
else:
    total = total
print("Tổng tiền phải trả là:", total)


print("-------------------------------------")
# Câu 2 

password = "123456"

attempts = 0
while attempts < 3:
    user_input = input("Hãy nhập mật khẩu: ")
    if user_input == password:
        print("Đăng nhập thành công!")
        break
    else:
        attempts += 1
        print("Mật khẩu sai, vui lòng nhập lại!")
else:
    print("Tài khoản đã bị khóa!")  

print("-------------------------------------")

# Câu 3
total_produce = 0
number_containers = 0


while True:
    n = input("Nhập số lượng sản phẩm:")
    if number_containers<0:
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
    elif number_containers ==0:
        break
    else:
        total_produce += 1


print("\n--- KẾT QUẢ THỐNG KÊ ---")
print(f"Tổng số thùng hàng hợp lệ đã đếm: {number_containers}")
print(f"Tổng số lượng sản phẩm thu được: {total_produce}")