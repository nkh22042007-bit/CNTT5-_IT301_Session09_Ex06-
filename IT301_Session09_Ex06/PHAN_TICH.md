# PHÂN TÍCH – PackingQueue

## 1. Trạng thái sau ba lần enqueue trong mã lỗi ban đầu

Ban đầu `head = None`, `tail = None`.

- `enqueue("TK101")`: `head` và `tail` cùng trỏ đến nút TK101.
- `enqueue("TK102")`: nhánh `else` gán `TK101.next = TK102`, nhưng không cập nhật `tail`; `tail` vẫn trỏ TK101.
- `enqueue("TK103")`: vì `tail` vẫn là TK101, phép gán `tail.next = node` ghi đè liên kết `TK101.next`, vốn đang trỏ TK102, thành trỏ TK103.

Sơ đồ thực tế sau ba lần gọi:

```text
head
 |
 v
[TK101] ----> [TK103] ----> None
   ^
   |
 tail

[TK102] ----> None       (bị tách khỏi chuỗi, không còn truy cập được từ head)
```

TK102 bị mất khỏi chuỗi vì lần enqueue TK103 ghi đè `TK101.next`. `tail` phải luôn được cập nhật thành nút mới sau mỗi lần enqueue.

## 2. Sửa enqueue và peek

Trong `enqueue`, sau khi nối nút mới (hoặc đặt `head` nếu hàng rỗng), luôn thực hiện `self.tail = node`. Khi đó chuỗi đúng là:

```text
head                              tail
 |                                  |
 v                                  v
[TK101] ----> [TK102] ----> [TK103] ----> None
```

Sau khi sửa enqueue, `peek()` vẫn sai vì mã cũ trả `self.tail.value`, tức đơn mới nhất ở cuối hàng (TK103). Theo FIFO, đơn sẽ được đóng gói tiếp theo nằm ở `head`, nên phải trả `self.head.value` (TK101).

## 3. Trường hợp lấy hết rồi thêm đơn mới

Sau khi sửa enqueue và peek, ba lần dequeue lần lượt lấy TK101, TK102, TK103. Sau lần dequeue lấy TK103:

```text
head = None
tail = TK103 (nút cũ, không còn thuộc hàng đợi)
_size = 0
```

Nếu không sửa dequeue, enqueue TK104 sẽ thấy `tail is not None` và nối TK104 vào `TK103.next`, nhưng `head` vẫn là `None`. Nút TK104 vì vậy không thể được lấy từ đầu hàng. Enqueue TK105 còn có thể ghi đè liên kết này nếu tail không được cập nhật.

Cần sửa `dequeue`: sau khi chuyển `head = head.next`, nếu `head is None` thì gán thêm `tail = None`. Khi đó enqueue TK104 nhận biết hàng rỗng, đặt cả `head` và `tail` trỏ đến TK104.

`enqueue` dựa vào `tail is None` để nhận biết hàng rỗng vì bất biến của cấu trúc là: hàng rỗng thì cả `head` và `tail` đều `None`; hàng có ít nhất một nút thì cả hai đều trỏ đến các nút hợp lệ. Điều này cho phép thêm cuối trong O(1), không cần duyệt chuỗi.

## 4. Độ phức tạp

| Thao tác | Big-O | Lý do |
|---|---:|---|
| `enqueue(order)` | O(1) | Nối trực tiếp sau `tail`, cập nhật `tail`. |
| `dequeue()` | O(1) | Bỏ nút tại `head`, cập nhật `head` và có thể `tail`. |
| `peek()` | O(1) | Đọc trực tiếp giá trị tại `head`. |
| `size()` | O(1) | Đọc biến đếm `_size`. |

Nếu không có `tail`, muốn thêm vào cuối chuỗi đơn liên kết phải đi từ `head` qua từng nút để tìm nút cuối; `enqueue` sẽ tốn O(n). (Trường hợp hàng rỗng vẫn O(1), nhưng độ phức tạp tổng quát là O(n).)

## 5. Bốn bộ dữ liệu kiểm thử

1. **Hàng có một đơn:** enqueue TK201; `peek()` mong đợi TK201, `size()` là 1; dequeue mong đợi TK201; sau đó `head is None`, `tail is None`, `size()` là 0.
2. **Lấy hết rồi thêm lại:** enqueue TK301, TK302; dequeue lần lượt mong đợi TK301, TK302; enqueue TK303; `peek()` và dequeue đều mong đợi TK303.
3. **Peek khi rỗng:** trên hàng mới tạo, `peek()` phải phát sinh `IndexError` với đúng thông báo `hàng đợi rỗng`.
4. **Thêm xen kẽ lấy:** enqueue A, enqueue B, dequeue mong đợi A, enqueue C, dequeue mong đợi B, dequeue mong đợi C; cuối cùng `size()` là 0 và cả `head`, `tail` đều `None`.

## 6. Vì sao test kiểm tra tail sau khi lấy hết?

Giá trị trả về của `dequeue()` vẫn có thể đúng ở lần lấy cuối, vì hàm đã đọc giá trị của `head` trước khi cập nhật con trỏ. Tuy nhiên, nếu không đặt `tail = None`, cấu trúc nội bộ bị sai: `head` là `None` nhưng `tail` vẫn trỏ vào nút cũ. Kiểm tra `q.tail is None` xác nhận bất biến “hàng rỗng thì cả head và tail đều None”, đồng thời bắt được lỗi chỉ bộc lộ ở lần enqueue tiếp theo. Đây là kiểm thử trạng thái, không chỉ kiểm thử giá trị trả về.
