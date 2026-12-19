# **Phân tích và thiết kế: Quay lại, Tiến tới VnExpress**

## **1\. Input / Output**

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Thông báo trong các bẫy |
| ----- | ----- | ----- | ----- |
| **Xem bài đang đọc** | **Không** | **Hiển thị mã bài hiện tại** | **Không có** |
| **Mở bài** | **Mã bài (str)** | **Mở bài mới** | **Mã sai định dạng, đang đọc bài đó** |
| **Quay lại** | **Không** | **Mở bài trước** | **Không có bài để quay lại** |
| **Tiến tới** | **Không** | **Mở bài tiếp theo** | **Không có bài để tiến tới** |
| **Xem lịch sử** | **1 hoặc 2** | **Hiển thị danh sách bài** | **Lựa chọn không hợp lệ, (trống)** |
| **Thoát** | **6** | **Kết thúc chương trình** | **Không có** |

## **2\. Luồng chương trình**

**Khởi tạo Reader, bài hiện tại là A100.**

**Hiển thị menu và nhập lựa chọn.**

**Mở bài: kiểm tra mã, thêm bài hiện tại vào back, xóa forward, cập nhật bài mới.**

**Quay lại: đưa bài hiện tại vào forward, lấy bài cuối back.**

**Tiến tới: đưa bài hiện tại vào back, lấy bài cuối forward.**

**Xem lịch sử: hiển thị danh sách, không thay đổi dữ liệu.**

**Thoát: kết thúc chương trình.**

**Nếu nhập sai: thông báo lỗi và tiếp tục menu.**

## **3\. Trạng thái sau từng thao tác**

| Thao tác | current | back (cũ → mới) | forward (đáy → đỉnh) |
| ----- | ----- | ----- | ----- |
| **Khởi tạo** | **A100** | **\[\]** | **\[\]** |
| **Mở A201** | **A201** | **\[A100\]** | **\[\]** |
| **Mở A202** | **A202** | **\[A100, A201\]** | **\[\]** |
| **Mở lại A202** | **A202** | **\[A100, A201\]** | **\[\]** |
| **Quay lại** | **A201** | **\[A100\]** | **\[A202\]** |
| **Quay lại** | **A100** | **\[\]** | **\[A202, A201\]** |
| **Tiến tới** | **A201** | **\[A100\]** | **\[A202\]** |
| **Mở A305** | **A305** | **\[A100, A201\]** | **\[\]** |

## **4\. deque(maxlen) và Big-O**

**deque(maxlen=5): Lưu tối đa 5 bài, khi thêm bài mới lúc đã đầy thì bài cũ nhất tự động bị xóa.**

**append(): Thêm bài vào cuối.**

**pop(): Lấy bài ở cuối.**

**popleft(): Lấy bài ở đầu.**

| Thao tác | Big-O |
| ----- | ----- |
| **deque.append()** | **O(1)** |
| **deque.pop()** | **O(1)** |
| **list.append()** | **O(1) trung bình** |
| **list.pop()** | **O(1)** |
| **list.pop(0)** | **O(n)** |
| **Xem lịch sử** | **O(n)** |

