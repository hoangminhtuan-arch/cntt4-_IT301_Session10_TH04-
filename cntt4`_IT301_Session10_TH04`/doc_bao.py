
"""
Nghiệp vụ nút Quay lại, Tiến tới trên ứng dụng đọc báo VnExpress.

current: Bài đang đọc.
back: Lưu tối đa 5 bài có thể quay lại.
forward: Lưu các bài có thể tiến tới.
"""

from collections import deque

MAX_BACK = 5


class Reader:
    """Lưu trạng thái đọc báo, bắt đầu từ trang chủ A100."""

    def __init__(self):
        self.current = "A100"
        self.back = deque(maxlen=MAX_BACK)
        self.forward = []


def check_code(text):
    """Kiểm tra và chuẩn hóa mã bài."""
    code = text.strip().upper()

    if len(code) != 4 or code[0] != "A" or not code[1:].isdigit():
        raise ValueError("Mã bài phải có dạng A và 3 chữ số")

    return code


def visit(reader, text):
    """Mở bài mới và xóa lịch sử tiến tới."""

    # Kiểm tra mã bài
    code = check_code(text)

    # Không mở lại bài đang đọc
    if code == reader.current:
        raise ValueError(f"Bạn đang đọc bài {code}")

    # Lưu bài hiện tại vào lịch sử quay lại
    reader.back.append(reader.current)

    # Mở bài mới nên xóa lịch sử tiến tới
    reader.forward.clear()

    # Cập nhật bài đang đọc
    reader.current = code

    return code


def go_back(reader):
    """Quay lại bài đã đọc trước đó."""

    # Kiểm tra lịch sử quay lại
    if not reader.back:
        raise ValueError("Không có bài để quay lại")

    # Lưu bài hiện tại vào lịch sử tiến tới
    reader.forward.append(reader.current)

    # Lấy bài gần nhất trong lịch sử quay lại
    reader.current = reader.back.pop()

    return reader.current


def go_forward(reader):
    """Tiến tới bài vừa rời đi."""

    # Kiểm tra lịch sử tiến tới
    if not reader.forward:
        raise ValueError("Không có bài để tiến tới")

    # Lưu bài hiện tại vào lịch sử quay lại
    reader.back.append(reader.current)

    # Lấy bài trên đỉnh ngăn xếp tiến tới
    reader.current = reader.forward.pop()

    return reader.current


def history(reader, which):
    """Xem lịch sử mà không làm thay đổi dữ liệu."""

    if which == "back":
        # Đảo ngược để bài gần nhất đứng trước
        return list(reversed(reader.back))

    elif which == "forward":
        # Bài trên đỉnh stack đứng trước
        return list(reversed(reader.forward))

    else:
        raise ValueError("Loại lịch sử không hợp lệ")
