class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

class LinkedStack:
    def __init__(self):
        self.head = None
    def push(self, value):
        self.head = Node(value, self.head)
    def peek(self):
        return self.head.value if self.head else None
    def pop(self):
        value = self.peek()
        if self.head:
            self.head = self.head.next
        return value
    def is_empty(self):
        return self.head is None

def clean(text):
    return text.strip()

def make_templates():
    return ['Khách: {ten_khach} - Đơn [ma_don]', 'Tổng tiền: (tong_tien) đồng', 'Ghi chú: "(không xuất hóa đơn đỏ" {ghi_chu}']

def check_template(text):
    """Trả (hợp lệ, thông báo); vị trí tính sau khi strip."""
    text = clean(text)
    if not text:
        return False, 'Mẫu in không được để trống'
    if len(text) > 200:
        return False, 'Mẫu in không được dài quá 200 ký tự'
    stack = LinkedStack()
    quote = None
    pairs = {')':'(', ']':'[', '}':'{'}
    for pos, char in enumerate(text, 1):
        if char == '"':
            quote = pos if quote is None else None
        elif quote is not None:
            continue
        elif char in '([{':
            stack.push((char, pos))
        elif char in pairs:
            if stack.is_empty():
                return False, f"Vị trí {pos}: dấu '{char}' không có ngoặc mở"
            opening, start = stack.peek()
            if opening != pairs[char]:
                return False, f"Vị trí {pos}: dấu '{char}' không khớp với '{opening}' ở vị trí {start}"
            stack.pop()
    if quote is not None:
        return False, f"Vị trí {quote}: dấu nháy kép chưa được đóng"
    if not stack.is_empty():
        opening, start = stack.peek()
        return False, f"Vị trí {start}: dấu '{opening}' chưa được đóng"
    return True, 'Hợp lệ'

def add_template(templates, text):
    valid, message = check_template(text)
    if valid:
        templates.append(clean(text))
    return valid, message
