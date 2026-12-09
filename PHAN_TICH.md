# Phân tích và thiết kế: đặt cọc CellphoneS

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách | sub (str): "1" hoặc "2". Nếu sub == "2": start_text (str) biểu diễn số nguyên từ 1 đến n | Cách 1: Chuỗi KH101 -> ... -> None và Tổng: [n] khách. Cách 2: Tối đa 3 dòng dạng [vị trí]. [mã] (trang cuối có thể ít hơn 3 khách) | Menu phụ sai: Lựa chọn không hợp lệ. Danh sách trống (xem trang): Lỗi: Danh sách đặt cọc đang trống. start_text không phải số nguyên: Lỗi: Vị trí phải là số nguyên. start_text ngoài 1..n: Lỗi: Vị trí phải từ 1 đến [n] |
| 2. Khách đặt cọc | code_text (str): mã khách dạng KH + 3 chữ số (không phân biệt hoa thường, có thể chứa khoảng trắng đầu/cuối) | Đã nhận cọc của [MÃ], vị trí [n]. | Mã sai định dạng: Lỗi: Mã khách phải có dạng KH và 3 chữ số. Mã trùng trong danh sách: Lỗi: Khách [MÃ] đã có trong danh sách |
| 3. Chèn khách ưu tiên | code_text (str): mã khách mới. pos_text (str): vị trí chèn từ 1 đến n + 1 | Đã chèn [MÃ] vào vị trí [pos]. | Kiểm tra mã trước vị trí: Mã sai dạng báo Lỗi: Mã khách phải có dạng KH và 3 chữ số; Mã trùng báo Lỗi: Khách [MÃ] đã có trong danh sách. pos_text không phải số nguyên: Lỗi: Vị trí phải là số nguyên. pos_text ngoài 1..n+1: Lỗi: Vị trí phải từ 1 đến [n + 1] |
| 4. Hủy suất theo vị trí | pos_text (str): vị trí cần hủy từ 1 đến n | Đã hủy suất của [MÃ] (vị trí [pos]). | Danh sách trống: Lỗi: Danh sách đặt cọc đang trống. pos_text không phải số nguyên: Lỗi: Vị trí phải là số nguyên. pos_text ngoài 1..n: Lỗi: Vị trí phải từ 1 đến [n] |
| 5. Thoát / Menu chính | choice (str): "1" đến "5" | Đã lưu danh sách đặt cọc. Tạm biệt! và kết thúc chương trình | Nhập khác 1..5: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

- Bắt đầu: Khởi tạo customers = make_list() gồm 5 khách mặc định KH101 -> KH102 -> KH103 -> KH104 -> KH105.
- Vòng lặp menu chính:
  - In menu gồm 5 lựa chọn và đọc choice = input("Chọn chức năng (1-5): ").strip().
  - Nếu choice == "1": In menu phụ (1. Toàn bộ  2. Một trang 3 khách) và đọc sub = input("Chọn cách xem: ").strip().
  - Nếu sub == "1": In customers.to_text() và dòng Tổng: [count] khách.
  - Nếu sub == "2": Đọc start_text, gọi page(customers, start_text) và in từng dòng [pos]. [code]. Nếu ném ValueError thì in Lỗi: [thông báo].
  - Nếu sub khác "1" và "2": In Lựa chọn không hợp lệ.
  - Nếu choice == "2": Đọc code_text, gọi deposit(customers, code_text) và in Đã nhận cọc của [code], vị trí [pos].. Nếu ném ValueError thì in Lỗi: [thông báo].
  - Nếu choice == "3": Đọc code_text và pos_text, gọi prioritize(customers, code_text, pos_text) và in Đã chèn [code] vào vị trí [pos].. Nếu ném ValueError thì in Lỗi: [thông báo].
  - Nếu choice == "4": Đọc pos_text, gọi cancel_at(customers, pos_text) và in Đã hủy suất của [code] (vị trí [pos]).. Nếu ném ValueError thì in Lỗi: [thông báo].
  - Nếu choice == "5": In Đã lưu danh sách đặt cọc. Tạm biệt! và thoát vòng lặp kết thúc chương trình.
  - Ngược lại: In Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5..

## 3. Sơ đồ con trỏ khi chèn, hủy

a) Chèn vào vị trí 1 (index = 0)
- Trường hợp danh sách đang rỗng (head = None, tail = None):
  - Trạng thái sau: head -> [new_node] -> None và tail -> [new_node].
  - Node đổi next: new_node.next = None.
  - Đổi head, tail: Cả head và tail cùng trỏ tới new_node.
- Trường hợp danh sách đã có phần tử:
  - Trước: head -> [A] -> [B] -> ... -> [tail] -> None
  - Sau: head -> [new_node] -> [A] -> [B] -> ... -> [tail] -> None
  - Node đổi next: new_node.next = head (trỏ vào node A cũ).
  - Đổi head, tail: head = new_node; tail giữ nguyên.

b) Chèn vào giữa (1 < vị trí <= n, tức 0 < index < n)
- Trước: ... -> [prev] ---------> [curr] -> ...
- Sau: ... -> [prev] -> [new_node] -> [curr] -> ...
- Node đổi next: Đầu tiên gán new_node.next = prev.next (trỏ tới curr), sau đó gán prev.next = new_node.
- Đổi head, tail: Không đổi cả head lẫn tail.

c) Chèn vào vị trí n + 1 (index = n, sau tail)
- Trước: head -> ... -> [old_tail] -> None (tail trỏ vào old_tail)
- Sau: head -> ... -> [old_tail] -> [new_node] -> None (tail trỏ vào new_node)
- Node đổi next: old_tail.next = new_node và new_node.next = None.
- Đổi head, tail: tail = new_node; head giữ nguyên (trừ khi danh sách ban đầu rỗng thì head cũng trỏ tới new_node).

d) Hủy vị trí n (index = n - 1, xóa tail)
- Trường hợp danh sách chỉ có 1 node (n = 1):
  - Trước: head -> [A], tail -> [A]
  - Sau: head = None, tail = None
  - Node đổi next: Không có node nào còn lại.
  - Đổi head, tail: Cả head và tail đều đổi thành None.
- Trường hợp danh sách có nhiều hơn 1 node (n > 1):
  - Trước: head -> ... -> [prev] -> [old_tail] -> None
  - Sau: head -> ... -> [prev] -> None (tail trỏ vào prev)
  - Node đổi next: prev.next = None (ngắt liên kết tới old_tail).
  - Đổi head, tail: tail = prev; head giữ nguyên.

## 4. Số node đi qua và Big-O

| Phương thức | Số node đi qua (vị trí k) | Big-O |
|---|---|---|
| get(index) | Đi qua k node từ head đến node thứ k (tức k - 1 bước nhảy .next) | O(n) (tốt nhất O(1) khi k = 1) |
| insert_at(index, value) | Tại vị trí 1 hoặc n + 1: 0 bước duyệt nhờ con trỏ head và tail. Tại vị trí giữa k: đi qua k - 1 node để tới prev (cộng thêm n bước nếu gọi count() kiểm tra biên) | O(1) tại đầu/cuối nếu không tính count(); O(n) tại vị trí k bất kỳ |
| remove_at(index) | Tại vị trí 1: 1 node (head). Tại vị trí k (2 <= k <= n, gồm cả vị trí cuối n): đi qua k - 1 node để tới prev | O(1) tại vị trí 1 (nếu không tính count()); O(n) tại vị trí bất kỳ và vị trí cuối n |
| page(customers, start_text) | Đi qua k - 1 node để tới vị trí bắt đầu k, sau đó duyệt thêm tối đa min(PAGE_SIZE, n - k + 1) node | O(n) (do phải duyệt tuần tự từ head tới vị trí k) |

## 5. So với list Python

- Với danh sách liên kết đơn (PreorderList): Khi chèn vào vị trí 1 (index = 0), chương trình chỉ cần cấp phát một Node mới, trỏ new_node.next = head và cập nhật lại con trỏ head = new_node. Không có phần tử nào hiện có bị di chuyển trong bộ nhớ nên độ phức tạp thao tác con trỏ là O(1). Đổi lại, mỗi node tốn thêm bộ nhớ lưu tham chiếu next và không truy cập trực tiếp phần tử thứ k theo chỉ số trong O(1) được.
- Với mảng động (list của Python): Các phần tử được lưu liên tiếp trong một vùng nhớ liền kề. Khi chèn vào vị trí đầu (lst.insert(0, x)), Python phải dịch chuyển toàn bộ n phần tử hiện có sang phải một vị trí để tạo ô trống ở chỉ số 0, do đó chi phí thời gian là O(n) (chưa kể trường hợp phải cấp phát lại vùng nhớ mới nếu mảng đầy).