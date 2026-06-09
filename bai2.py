# # Biến toàn cục lưu tổng điểm hiện tại của khách hàng
# total_points = 100
# # Hàm cộng điểm thưởng
# def add_reward_points(points_earned):
# # Cố gắng lấy tổng điểm cũ cộng thêm điểm mới
# total_points = total_points + points_earned
# print("Đã cộng thêm", points_earned, "điểm.")
# # Khách mua hàng được thưởng 50 điểm
# add_reward_points(50)
# # In ra kết quả
# print("Tổng điểm hiện tại của khách hàng:", total_points)
'''
Biến total_points được khai báo ở dòng 2 là biến toàn cục (Global) hay cục bộ (Local)? Tại sao?
là biến toàn cục vì nó được định nghĩa ở ngoài cùng của file code, không nằm trong bất kỳ khối lệnh hay hàm nào.

Hãy giải thích thông báo lỗi: UnboundLocalError: local variable 'total_points' referenced before assignment. Tại sao Python lại coi total_points bên trong hàm là biến cục bộ (local variable) dù bên ngoài đã khai báo rồi?
lỗi này nghĩa là biến cục bộ đang được tham chiếu trước khi được gán giá trị. Python coi total_points trong hàm là biến cục bộ vì trong thân hàm xuất hiện phép gán gán lại giá trị cho nó (total_points = ...). Khi có phép gán này mà không khai báo từ khóa đặc biệt, Python mặc định đây là biến cục bộ mới nên khi thực hiện tính toán ở vế phải dấu bằng, nó không tìm thấy giá trị ban đầu của biến cục bộ đó.

Nếu chúng ta chỉ muốn đọc (print) biến total_points bên trong hàm thay vì thay đổi (gán) nó thì chương trình có bị lỗi không?
không bị lỗi, vì Python cho phép truy cập và đọc giá trị của biến toàn cục từ bên trong hàm thoải mái.

Cách sửa 1: Từ khóa (keyword) nào trong Python giúp chúng ta khai báo bên trong hàm rằng: "Hãy sử dụng và thay đổi biến toàn cục ở bên ngoài, đừng tạo biến cục bộ mới"? Viết lại dòng lệnh đó.
từ khóa global. dòng lệnh viết lại: global total_points

Cách sửa 2 (Clean code hơn - Ưu tiên): Thay vì can thiệp trực tiếp vào biến toàn cục, một hàm tốt (pure function) nên nhận tham số đầu vào (tổng điểm cũ, điểm mới) và dùng lệnh gì để trả về tổng điểm đã cộng?
sử dụng lệnh return để trả về tổng điểm đã cộng.
'''

def add_reward_points(current_points, points_earned):
    print(f"đã cộng thêm {points_earned} điểm.")
    return current_points + points_earned

total_points = 100
total_points = add_reward_points(total_points, 50)

print("tổng điểm hiện tại của khách hàng:", total_points)