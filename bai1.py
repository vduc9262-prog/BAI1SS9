
# students = ['huyen','dat','duong','huy']

# for i, student in enumerate(students):
#     print(f"{i+1}. {student}")


delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]


delivery_orders.append("GE004")


delivery_orders.insert(0,"GE000")

delivery_orders[2] =  "GE002-UPDATED"

delivery_orders.remove("GE003-CANCEL")


transferred_order = delivery_orders.pop(3)



print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)




# Phương thức remove() xóa phần tử theo giá trị.
# Muốn xóa GE003-CANCEL cần viết: delivery_orders.remove("GE003-CANCEL")
# Phương thức pop() dùng để lấy ra và đồng thời xóa phần tử cuối cùng của danh sách.
# Chương trình báo lỗi khi in transferred_order vì chưa gán giá trị từ pop() vào biến đó.
# Để lưu đơn hàng vừa lấy ra bằng pop: transferred_order = delivery_orders.pop()

