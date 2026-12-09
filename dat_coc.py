"""Nghiệp vụ danh sách đặt cọc trước điện thoại mới của CellphoneS.

Danh sách là danh sách liên kết đơn có head (khách đặt sớm nhất), tail (khách cuối). Mỗi node giữ mã khách "KH" + 3 chữ số.
Vị trí người dùng nhập đếm từ 1; chỉ số trong lớp đếm từ 0. Không dùng list Python để lưu danh sách.
"""

PAGE_SIZE = 3


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    """Danh sách liên kết đơn có head, tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Có sẵn. Chuỗi dạng "A -> B -> None"."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def count(self):
        """Số node, đếm bằng cách duyệt từ head."""
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def add_last(self, value):
        """Thêm value vào cuối (sau tail)."""
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def get(self, index):
        """Giá trị của node thứ index (đếm từ 0); ngoài 0..count()-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")
        current = self.head
        step = 0
        while current is not None and step < index:
            current = current.next
            step += 1
        if current is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        return current.value

    def insert_at(self, index, value):
        """Chèn value để nó đứng ở chỉ số index (0 là trước head, count() là sau tail); ngoài 0..count() báo IndexError("Chỉ số ngoài phạm vi")."""
        n = self.count()
        if index < 0 or index > n:
            raise IndexError("Chỉ số ngoài phạm vi")
        if index == 0:
            new_node = Node(value, self.head)
            self.head = new_node
            if self.tail is None:
                self.tail = new_node
            return
        if index == n:
            self.add_last(value)
            return
        prev = self.head
        for _ in range(index - 1):
            prev = prev.next
        new_node = Node(value, prev.next)
        prev.next = new_node

    def remove_at(self, index):
        """Xóa node ở chỉ số index, trả về giá trị; ngoài 0..count()-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        n = self.count()
        if index < 0 or index >= n:
            raise IndexError("Chỉ số ngoài phạm vi")
        if index == 0:
            removed_val = self.head.value
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            return removed_val
        prev = self.head
        for _ in range(index - 1):
            prev = prev.next
        target = prev.next
        removed_val = target.value
        prev.next = target.next
        if index == n - 1:
            self.tail = prev
        return removed_val


def make_list():
    """Có sẵn. Danh sách mẫu KH101 đến KH105."""
    customers = PreorderList()
    for k in range(101, 106):
        customers.add_last("KH%d" % k)
    return customers


def check_code(customers, text):
    """Mã khách viết hoa, bỏ khoảng trắng; sai dạng báo ValueError("Mã khách phải có dạng KH và 3 chữ số"),
    đã có báo ValueError("Khách <mã> đã có trong danh sách")."""
    code = text.strip().upper()
    if len(code) != 5 or not code.startswith("KH") or not code[2:].isdigit():
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")
    current = customers.head
    while current is not None:
        if current.value == code:
            raise ValueError(f"Khách {code} đã có trong danh sách")
        current = current.next
    return code


def parse_position(text, largest):
    """Vị trí (số nguyên 1..largest). Không phải số nguyên: ValueError("Vị trí phải là số nguyên");
    ngoài khoảng: ValueError("Vị trí phải từ 1 đến <largest>")."""
    raw = text.strip()
    if raw.startswith("-"):
        is_int = len(raw) > 1 and raw[1:].isdigit()
    else:
        is_int = raw.isdigit()
    if not is_int:
        raise ValueError("Vị trí phải là số nguyên")
    pos = int(raw)
    if pos < 1 or pos > largest:
        raise ValueError(f"Vị trí phải từ 1 đến {largest}")
    return pos


def deposit(customers, text):
    """Khách đặt cọc: thêm vào cuối; trả về (mã, vị trí)."""
    code = check_code(customers, text)
    customers.add_last(code)
    return (code, customers.count())


def prioritize(customers, text, position_text):
    """Chèn khách ưu tiên vào vị trí 1..count()+1; trả về (mã, vị trí). Kiểm tra mã trước, vị trí sau."""
    code = check_code(customers, text)
    n = customers.count()
    pos = parse_position(position_text, n + 1)
    customers.insert_at(pos - 1, code)
    return (code, pos)


def cancel_at(customers, position_text):
    """Hủy suất ở vị trí 1..count(); trả về (mã, vị trí). Danh sách rỗng báo ValueError("Danh sách đặt cọc đang trống")."""
    n = customers.count()
    if n == 0:
        raise ValueError("Danh sách đặt cọc đang trống")
    pos = parse_position(position_text, n)
    code = customers.remove_at(pos - 1)
    return (code, pos)


def page(customers, start_text):
    """Tối đa PAGE_SIZE khách từ vị trí start (1..count()): list các cặp (vị trí, mã)."""
    n = customers.count()
    if n == 0:
        raise ValueError("Danh sách đặt cọc đang trống")
    start_pos = parse_position(start_text, n)
    result = []
    current = customers.head
    for _ in range(start_pos - 1):
        current = current.next
    step = 0
    while current is not None and step < PAGE_SIZE:
        result.append((start_pos + step, current.value))
        current = current.next
        step += 1
    return result